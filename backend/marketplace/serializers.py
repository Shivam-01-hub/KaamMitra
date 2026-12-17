from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import Bid, ContractorProfile, Job, Review
User = get_user_model()
class UserSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source="display_name", read_only=True)
    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name", "name", "role", "phone", "city"]
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    class Meta:
        model = User
        fields = ["username", "email", "password", "first_name", "last_name", "role", "phone", "city"]
    def validate_role(self, value):
        if value not in ("customer", "contractor"): raise serializers.ValidationError("Choose customer or contractor.")
        return value
    def validate_password(self, value):
        validate_password(value)
        return value
    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        if user.role == "contractor": ContractorProfile.objects.create(user=user)
        return user
class ContractorSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = ContractorProfile
        fields = ["user", "headline", "bio", "skills", "years_experience", "verified", "rating", "completed_jobs"]
class BidSerializer(serializers.ModelSerializer):
    contractor = UserSerializer(read_only=True)
    class Meta:
        model = Bid
        fields = ["id", "job", "contractor", "amount", "message", "timeline_days", "created_at"]
        read_only_fields = ["id", "job", "contractor", "created_at"]
class JobSerializer(serializers.ModelSerializer):
    customer = UserSerializer(read_only=True)
    bid_count = serializers.IntegerField(source="bids.count", read_only=True)
    bids = serializers.SerializerMethodField()
    class Meta:
        model = Job
        fields = ["id", "customer", "title", "description", "category", "city", "budget", "status", "created_at", "deadline", "hired_contractor", "bid_count", "bids"]
        read_only_fields = ["id", "customer", "status", "created_at", "hired_contractor"]
    def get_bids(self, job):
        request = self.context.get("request")
        if request and request.user.is_authenticated and (request.user == job.customer or request.user.is_staff):
            return BidSerializer(job.bids.select_related("contractor").all(), many=True).data
        return []
class ReviewSerializer(serializers.ModelSerializer):
    customer = UserSerializer(read_only=True)
    class Meta:
        model = Review
        fields = ["id", "job", "customer", "contractor", "rating", "comment", "created_at"]
        read_only_fields = ["id", "job", "customer", "contractor", "created_at"]
    def validate_rating(self, value):
        if not 1 <= value <= 5: raise serializers.ValidationError("Choose a rating from 1 to 5.")
        return value
