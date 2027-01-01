from django.db import models

# Create your models here.
class Activity(models.Model):   
      title = models.CharField(max_length=200)
description = models.TextField()
date = models.DateField()
location = models.CharField(max_length=200)

def  __str__ (self):
    return self.title

class SDGGoal(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def  __str__ (self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=50,default='proposed')
    start_date = models.DateField(null=True,blank=True)
    end_date = models.DateField(null=True,blank=True)
    goals = models.ManyToManyField(SDGGoal,related_name='projects',blank=True)

    def  __str__ (self):
        return self.title

class MembershipApplication(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    interest = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50,default='pending')

    def  __str__ (self):
        return self.full_name

class Member(models.Model):
    application = models.OneToOneField(MembershipApplication,on_delete=models.SET_NULL,null=True,blank=True) 
    full_name = models.CharField(max_length=200)  
    email = models.EmailField(unique=True)  
    joined_on = models.DateField(auto_now_add=True)
    role = models.CharField(max_length=50,default='member')   

    def  __str__ (self):
        return self.full_name

class ActivityParticipant(models.Model):
    activity = models.ForeignKey(Activity,on_delete=models.CASCADE)
    member = models.ForeignKey(Member,on_delete=models.CASCADE)  

    class Meta:
        unique_together = ('activity','member')

        def  __str__ (self):
            return f"{self.member.full_name}-{self.activity.title}"

class ContactMessage(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    submitted_at =models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50,default='unread')

    def  __str__ (self):
        return self.subject

class GalleryImage(models.Model):
    activity = models.ForeignKey(Activity,on_delete=models.SET_NULL,null=True,blank=True) 
    title = models.CharField(max_length=200)
    image_path = models.CharField(max_length=255)
    caption=models.TextField(blank=True)
    uploaded_at=models.DateTimeField(auto_now_add=True)

    def  __str__ (self):
        return self.title       





    

    