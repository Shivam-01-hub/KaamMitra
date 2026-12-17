from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import BidListCreate, ContractorList, JobViewSet, ReviewCreate, hire, job_status, login, register
router = DefaultRouter()
router.register("jobs", JobViewSet, basename="job")
urlpatterns = [path("auth/register/", register), path("auth/login/", login), path("contractors/", ContractorList.as_view()), path("jobs/<int:job_id>/bids/", BidListCreate.as_view()), path("jobs/<int:job_id>/hire/<int:bid_id>/", hire), path("jobs/<int:job_id>/status/", job_status), path("jobs/<int:job_id>/review/", ReviewCreate.as_view()), path("", include(router.urls))]
