import uuid

from django.contrib.auth.models import AbstractUser, Permission, Group
from django.db import models


# Create your models here.

class CustomerUser(AbstractUser):
    email = models.EmailField(max_length=255, unique=True, null=False, blank=False)
    phone_number = models.CharField(max_length=12, null=True, blank=True, unique=True, )
    user_hash = models.UUIDField(
        default=uuid.uuid4, editable=False, null=True, blank=True
    )
    is_admin = models.BooleanField(default=False)
    whatsapp_number = models.CharField(max_length=12, null=True, blank=True, unique=True, )



class JobPost(models.Model):
    card_id = models.CharField(max_length=255, null=True)
    match_status = models.CharField(max_length=255, null=True)
    posted_on_date = models.CharField(max_length=255, null=True)
    job_description = models.TextField(null=True)
    title = models.CharField(max_length=255, null=True)
    poster_id = models.CharField(max_length=255, null=True)
    created_at = models.CharField(max_length=255, null=True)
    location_id = models.CharField(max_length=255, null=True)
    company_id = models.CharField(max_length=255, null=True)
    company_loc = models.CharField(max_length=255, null=True)
    company_lpt = models.CharField(max_length=255, null=True)
    company_name = models.CharField(max_length=255, null=True)
    company_emp_cont = models.CharField(max_length=255, null=True)

    def __str__(self):
        return self.title
