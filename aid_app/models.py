from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class AidRequest(models.Model):
    URGENCY_LEVELS = [
        ('low', 'Low'),
        ('medium', 'Medium'), 
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    urgency = models.CharField(max_length=10, choices=URGENCY_LEVELS, default='medium')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='pending')
    location = models.CharField(max_length=100)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title

class Resource(models.Model):
    CATEGORY_CHOICES = [
        ('food', 'Food'),
        ('shelter', 'Shelter'),
        ('medical', 'Medical'),
        ('clothing', 'Clothing'),
        ('financial', 'Financial'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField()
    quantity_available = models.IntegerField(default=0)
    location = models.CharField(max_length=100)
    contact_info = models.CharField(max_length=200)
    
    def __str__(self):
        return self.name
    