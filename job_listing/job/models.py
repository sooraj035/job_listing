from django.db import models
# Create your models here.


class Job(models.Model):
    company_name = models.CharField( max_length=100)
    job_role = models.CharField( max_length=100)
    salary =models.IntegerField(max_length=100)
    posted_date = models.DateTimeField( auto_now_add=True)
    isActive = models.BooleanField( default=True)
