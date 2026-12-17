from django.contrib.auth import authenticate
from django.db.models import Q
from rest_framework import generics, permissions, status, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.response import Response
from .models import Bid, ContractorProfile, Job
from .serializers import BidSerializer, ContractorSerializer, JobSerializer, RegisterSerializer, ReviewSerializer, UserSerializer
@api_view(["POST"])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    return Response({"token": Token.objects.create(user=user).key, "user": UserSerializer(user).data}, status=status.HTTP_201_CREATED)
@api_view(["POST"])
def login(request):
    user = authenticate(username=request.data.get("username", ""), password=request.data.get("password", ""))
    if not user: return Response({"detail": "Username or password is incorrect."}, status=status.HTTP_400_BAD_REQUEST)
    token, _ = Token.objects.get_or_create(user=user)
    return Response({"token": token.key, "user": UserSerializer(user).data})
class JobViewSet(viewsets.ModelViewSet):
    serializer_class = JobSerializer
    def get_queryset(self):
        qs = Job.objects.select_related("customer").prefetch_related("bids__contractor")
        p = self.request.query_params
        if self.request.user.is_authenticated and self.request.user.role == "customer" and p.get("mine") == "true": qs = qs.filter(customer=self.request.user)
        else: qs = qs.filter(status="open")
        for field in ("city", "category"):
            if p.get(field): qs = qs.filter(**{f"{field}__icontains": p[field]})
        if p.get("q"): qs = qs.filter(Q(title__icontains=p["q"]) | Q(description__icontains=p["q"]))
        if p.get("max_budget", "").isdigit(): qs = qs.filter(budget__lte=int(p["max_budget"]))
        return qs
    def get_permissions(self):
        return [permissions.IsAuthenticated()] if self.action in ("create", "update", "partial_update", "destroy") else [permissions.AllowAny()]
    def perform_create(self, serializer):
        if self.request.user.role != "customer": raise PermissionDenied("Only customers can post jobs.")
        serializer.save(customer=self.request.user)
    def perform_update(self, serializer):
        job = self.get_object()
        if job.customer != self.request.user and not self.request.user.is_staff: raise PermissionDenied("Only the customer can edit this job.")
        serializer.save()
    def perform_destroy(self, instance):
        if instance.customer != self.request.user and not self.request.user.is_staff: raise PermissionDenied("Only the customer can delete this job.")
        instance.delete()
    def retrieve(self, request, *args, **kwargs):
        job = self.get_object()
        if job.status != "open" and (not request.user.is_authenticated or (request.user != job.customer and not request.user.is_staff)): raise PermissionDenied("This job is not available.")
        return Response(self.get_serializer(job).data)
class ContractorList(generics.ListAPIView):
    queryset = ContractorProfile.objects.select_related("user").all()
    serializer_class = ContractorSerializer
    permission_classes = [permissions.AllowAny]
class BidListCreate(generics.ListCreateAPIView):
    serializer_class = BidSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        job = generics.get_object_or_404(Job, pk=self.kwargs["job_id"])
        if self.request.user != job.customer and self.request.user.role != "admin": raise PermissionDenied("Only the job's customer can view quotations.")
        return job.bids.select_related("contractor")
    def perform_create(self, serializer):
        job = generics.get_object_or_404(Job, pk=self.kwargs["job_id"])
        user = self.request.user
        if user.role != "contractor": raise PermissionDenied("Only contractors can submit quotations.")
        if job.status != "open": raise ValidationError("This job is no longer accepting quotations.")
        if user.city and job.city.lower() != user.city.lower(): raise ValidationError("This job is outside your registered city.")
        serializer.save(job=job, contractor=user)
@api_view(["POST"])
@permission_classes([permissions.IsAuthenticated])
def hire(request, job_id, bid_id):
    job = generics.get_object_or_404(Job, pk=job_id)
    if request.user != job.customer: raise PermissionDenied("Only the job's customer can hire.")
    if job.status != "open": raise ValidationError("This job has already been assigned or closed.")
    bid = generics.get_object_or_404(Bid, pk=bid_id, job=job)
    job.hired_contractor = bid.contractor
    job.status = "hired"
    job.save(update_fields=["hired_contractor", "status"])
    return Response(JobSerializer(job, context={"request": request}).data)
@api_view(["PATCH"])
@permission_classes([permissions.IsAuthenticated])
def job_status(request, job_id):
    job = generics.get_object_or_404(Job, pk=job_id)
    if request.user != job.customer and request.user != job.hired_contractor: raise PermissionDenied("Only the customer or hired contractor can update this job.")
    next_status = request.data.get("status")
    transitions = {"hired": {"in_progress", "cancelled"}, "in_progress": {"completed", "cancelled"}}
    if next_status not in transitions.get(job.status, set()): raise ValidationError("This status change is not allowed.")
    job.status = next_status
    job.save(update_fields=["status"])
    return Response(JobSerializer(job, context={"request": request}).data)
class ReviewCreate(generics.CreateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]
    def perform_create(self, serializer):
        job = generics.get_object_or_404(Job, pk=self.kwargs["job_id"])
        if job.customer != self.request.user or job.status != "completed": raise PermissionDenied("Only the customer can review a completed job.")
        if not job.hired_contractor: raise ValidationError("This job has no hired contractor.")
        serializer.save(job=job, customer=self.request.user, contractor=job.hired_contractor)
