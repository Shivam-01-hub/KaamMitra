import secrets
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from marketplace.models import Bid, ContractorProfile, Job

class Command(BaseCommand):
    help = "Create sample Lucknow and Kanpur customers, professionals, jobs, and quotes."
    def handle(self, *args, **options):
        User = get_user_model()
        demo_password = secrets.token_urlsafe(18)
        customer, _ = User.objects.get_or_create(username="ananya", defaults={"first_name":"Ananya", "last_name":"Sharma", "email":"ananya@example.in", "role":"customer", "city":"Lucknow"})
        customer.set_password(demo_password); customer.save()
        pros = []
        for username, first, last, city, skill, rating in [("rahul_paints", "Rahul", "Verma", "Lucknow", "Painting", 4.9), ("imran_builds", "Imran", "Khan", "Lucknow", "Renovation", 4.8), ("sanjay_home", "Sanjay", "Mishra", "Kanpur", "Home repair", 4.7)]:
            pro, _ = User.objects.get_or_create(username=username, defaults={"first_name":first, "last_name":last, "email":f"{username}@example.in", "role":"contractor", "city":city})
            pro.set_password(demo_password); pro.save()
            profile, _ = ContractorProfile.objects.get_or_create(user=pro)
            profile.headline = f"Trusted {skill.lower()} specialist"
            profile.bio = f"Local professional with a focus on quality {skill.lower()} work and clear communication."
            profile.skills = [skill, "Home services"]
            profile.years_experience = 6
            profile.verified = True
            profile.rating = rating
            profile.completed_jobs = 28
            profile.save()
            pros.append(pro)
        examples = [("3 BHK house painting, full interior", "Looking for a painter for the full interior of our new 3 BHK. Please include materials and labour in your quote.", "Painting", "Lucknow", 15000), ("Kitchen cabinets repair & polish", "Need professional carpentry work for a few kitchen cabinets and a fresh wood polish.", "Home repair", "Lucknow", 8500), ("Bathroom fittings installation", "Replacing shower and basin fittings in a 2 bathroom apartment.", "Plumbing", "Kanpur", 6200)]
        for idx, (title, description, category, city, budget) in enumerate(examples):
            job, _ = Job.objects.get_or_create(customer=customer, title=title, defaults={"description":description, "category":category, "city":city, "budget":budget})
            if idx < 2:
                Bid.objects.get_or_create(job=job, contractor=pros[idx], defaults={"amount":budget - 1000, "message":"I can visit and begin this week. Materials and cleanup included.", "timeline_days":5})
        self.stdout.write(self.style.SUCCESS(f"Demo data ready. Sign in as ananya, rahul_paints, imran_builds, or sanjay_home. Temporary shared demo password: {demo_password}"))
