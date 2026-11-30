from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Job(models.Model):

    JOB_TYPE_CHOICES = [
        ('Full Time', 'Full Time'),
        ('Part Time', 'Part Time'),
        ('Internship', 'Internship'),
        ('Remote', 'Remote'),
    ]

    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=100)

    job_type = models.CharField(
        max_length=20,
        choices=JOB_TYPE_CHOICES
    )
    category = models.CharField(max_length=100, blank=True)
    
    description = models.TextField()

    salary = models.CharField(max_length=100, blank=True)

    skills = models.CharField(max_length=300)

    posted_date = models.DateTimeField(auto_now_add=True)

    application_deadline = models.DateField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.title
class  CandidateProfile(models.Model):

      user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

      full_name = models.CharField(max_length=150, blank=True)

      phone = models.CharField(max_length=15, blank=True)

      education = models.CharField(max_length=200, blank=True)

      skills = models.TextField()

      resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True
    )

      def __str__(self):
        return self.user.username

class Application(models.Model):
    STATUS_CHOICES = [
        ('Applied', 'Applied'),
        ('Under Review', 'Under Review'),
        ('Shortlisted', 'Shortlisted'),
        ('Rejected', 'Rejected'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE
    )
    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Applied'
    )

    def __str__(self):
        return self.user.username + ' - ' + self.job.title