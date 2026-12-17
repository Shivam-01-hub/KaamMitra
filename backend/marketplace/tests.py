import secrets
from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from .models import Bid, Job
class MarketplaceApiTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.test_password = secrets.token_urlsafe(18)
        self.customer = User.objects.create_user(username="customer", password=self.test_password, role="customer", city="Lucknow")
        self.contractor = User.objects.create_user(username="contractor", password=self.test_password, role="contractor", city="Lucknow")
        self.job = Job.objects.create(customer=self.customer, title="Paint a home", description="Two bedrooms", category="Painting", city="Lucknow", budget=15000)
        self.client = APIClient()
    def test_register_hides_password_and_creates_customer(self):
        password = secrets.token_urlsafe(18)
        response = self.client.post("/api/auth/register/", {"username":"newperson", "password":password, "email":"new@example.in", "role":"customer", "city":"Jaipur"})
        self.assertEqual(response.status_code, 201)
        self.assertNotIn("password", response.data["user"])
        login = self.client.post("/api/auth/login/", {"username":"newperson", "password":password})
        self.assertEqual(login.status_code, 200)
        self.assertTrue(login.data["token"])
        self.assertEqual(login.data["user"]["role"], "customer")
    def test_contractor_registration_creates_profile_and_login_works(self):
        password = secrets.token_urlsafe(18)
        response = self.client.post("/api/auth/register/", {"username":"newpro", "password":password, "email":"pro@example.in", "role":"contractor", "city":"Lucknow"})
        self.assertEqual(response.status_code, 201)
        self.assertTrue(hasattr(get_user_model().objects.get(username="newpro"), "contractor_profile"))
        login = self.client.post("/api/auth/login/", {"username":"newpro", "password":password})
        self.assertEqual(login.status_code, 200)
        self.assertEqual(login.data["user"]["role"], "contractor")
    def test_customer_can_post_job(self):
        self.client.force_authenticate(self.customer)
        response = self.client.post("/api/jobs/", {"title":"Repaint the living room", "description":"Paint walls and ceiling in two coats.", "category":"Painting", "city":"Lucknow", "budget":9000})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["customer"]["id"], self.customer.id)
        self.assertEqual(response.data["budget"], 9000)
    def test_contractor_can_quote_and_customer_can_hire(self):
        self.client.force_authenticate(self.contractor)
        response = self.client.post(f"/api/jobs/{self.job.id}/bids/", {"amount":14000, "message":"Materials included", "timeline_days":5})
        self.assertEqual(response.status_code, 201)
        bid = Bid.objects.get(job=self.job, contractor=self.contractor)
        self.client.force_authenticate(self.customer)
        hired = self.client.post(f"/api/jobs/{self.job.id}/hire/{bid.id}/")
        self.assertEqual(hired.status_code, 200)
        self.job.refresh_from_db()
        self.assertEqual(self.job.status, "hired")
        self.client.force_authenticate(self.contractor)
        started = self.client.patch(f"/api/jobs/{self.job.id}/status/", {"status":"in_progress"}, format="json")
        self.assertEqual(started.status_code, 200)
        self.client.force_authenticate(self.customer)
        completed = self.client.patch(f"/api/jobs/{self.job.id}/status/", {"status":"completed"}, format="json")
        self.assertEqual(completed.status_code, 200)
        reviewed = self.client.post(f"/api/jobs/{self.job.id}/review/", {"rating":5, "comment":"Great work."})
        self.assertEqual(reviewed.status_code, 201)
    def test_wrong_role_cannot_quote(self):
        self.client.force_authenticate(self.customer)
        response = self.client.post(f"/api/jobs/{self.job.id}/bids/", {"amount":14000})
        self.assertEqual(response.status_code, 403)
    def test_public_job_feed_does_not_expose_quotes(self):
        Bid.objects.create(job=self.job, contractor=self.contractor, amount=14000)
        response = self.client.get("/api/jobs/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data[0]["bid_count"], 1)
        self.assertEqual(response.data[0]["bids"], [])
