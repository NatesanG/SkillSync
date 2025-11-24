from django.db import models

class JobSeeker(models.Model):
    Id = models.AutoField(primary_key=True)
    Name = models.CharField(max_length=100)
    Email = models.EmailField()
    Password = models.CharField(max_length=100)
    Confirm_Password = models.CharField(max_length=100)

    class Meta:
        db_table = 'job_seeker'  

class Recruiter(models.Model):
    Id = models.AutoField(primary_key=True)
    Organization_Name = models.CharField(max_length=100)
    Organization_Email = models.EmailField()
    Password = models.CharField(max_length=100)
    Confirm_Password = models.CharField(max_length=100)

    class Meta:
        db_table="recruiter"

class JobPosting(models.Model):
    Id = models.AutoField(primary_key=True)
    Organization_Name = models.CharField(max_length=100)
    Role = models.CharField(max_length=100)
    Job_Desc=models.TextField()
    Location=models.CharField(max_length=200)
    Job_type=models.CharField(max_length=100)
    Experience=models.IntegerField()
    Qualification=models.TextField()
    Skills=models.TextField()
    Vacancy=models.IntegerField()
    Deadline=models.DateField()
    Salary=models.CharField(max_length=100)
    Contact=models.EmailField()

    class Meta:
        db_table="job_postings"
    

