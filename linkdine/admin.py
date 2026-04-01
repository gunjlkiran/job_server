from django.contrib import admin

# Register your models here.
from .models import CustomerUser, JobPost

admin.site.register(CustomerUser)
admin.site.register(JobPost)