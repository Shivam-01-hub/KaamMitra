from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Bid, ContractorProfile, Job, Review, User
admin.site.register(User, UserAdmin)
admin.site.register([ContractorProfile, Job, Bid, Review])
