from django.contrib.auth.models import AbstractUser
from django.db import models
class User(AbstractUser):
    ROLE_CHOICES = [("customer", "Customer"), ("contractor", "Contractor"), ("admin", "Admin")]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="customer")
    phone = models.CharField(max_length=16, blank=True)
    city = models.CharField(max_length=80, blank=True)
    @property
    def display_name(self): return self.get_full_name() or self.username
class ContractorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="contractor_profile")
    headline = models.CharField(max_length=160, blank=True)
    bio = models.TextField(blank=True)
    skills = models.JSONField(default=list, blank=True)
    years_experience = models.PositiveSmallIntegerField(default=0)
    verified = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=0)
    completed_jobs = models.PositiveIntegerField(default=0)
class Job(models.Model):
    STATUS_CHOICES = [(s, s.replace("_", " ").title()) for s in ("open", "hired", "in_progress", "completed", "cancelled")]
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="jobs")
    title = models.CharField(max_length=140)
    description = models.TextField()
    category = models.CharField(max_length=80)
    city = models.CharField(max_length=80)
    budget = models.PositiveIntegerField(help_text="Budget in INR")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="open")
    created_at = models.DateTimeField(auto_now_add=True)
    deadline = models.DateField(null=True, blank=True)
    hired_contractor = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name="hired_jobs")
    class Meta: ordering = ["-created_at"]
class Bid(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="bids")
    contractor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bids")
    amount = models.PositiveIntegerField(help_text="Quotation in INR")
    message = models.TextField(blank=True)
    timeline_days = models.PositiveSmallIntegerField(default=7)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["amount", "created_at"]
        constraints = [models.UniqueConstraint(fields=["job", "contractor"], name="one_bid_per_contractor_job")]
class Review(models.Model):
    job = models.OneToOneField(Job, on_delete=models.CASCADE, related_name="review")
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews_given")
    contractor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews_received")
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
