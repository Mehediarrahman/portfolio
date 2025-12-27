from django.db import models
from django.contrib.auth.models import AbstractUser

class UserModel(AbstractUser):
    def __str__(self):
        return f"{self.username}"

class UserDetailsModel(models.Model):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE,null=True,related_name='userinfo')
    full_name = models.CharField(max_length=150, null=True)
    phone = models.CharField(max_length=150,null=True)
    address = models.CharField(max_length=150, null=True)
    profile_image = models.ImageField(upload_to='Media/user_profile', null=True)
    
    def __str__(self):
        return f"{self.full_name}"
    
class ProjectsModel(models.Model):
    user = models.ForeignKey(UserModel, on_delete=models.CASCADE,null=True)
    project_name = models.CharField(max_length=150, null=True)
    descriptions = models.TextField(null=True)
    completed_date = models.DateField(auto_now=True,null=True)
    
    def __str__(self):
        return f"{self.project_name}"
    
    
class WorkexperienceModel(models.Model):
    user = models.ForeignKey(UserModel, on_delete=models.CASCADE,null=True)
    company_name = models.CharField(max_length=150, null=True)
    designation = models.CharField(max_length=150, null=True)
    start_date = models.DateField(null=True)
    end_date = models.DateField(null=True)
    def __str__(self):
        return f"{self.company_name}-Company.{self.designation}"
    
class EducationalModel(models.Model):
    GRADE ={
        ("A+","A+"),
        ("A","A"),
        ("A-","A-"),
        ("B","B"),
        ("C","C"),
    }
    user = models.ForeignKey(UserModel, on_delete=models.CASCADE,null=True)
    degree = models.CharField(max_length=150, null=True)
    institute = models.CharField(max_length=150, null=True)
    grade = models.CharField(choices=GRADE, max_length=50,null=True)
    passing_year = models.IntegerField(null=True)
    
    
    def __str__(self):
        return f"{self.degree}"
# Create your models here.
