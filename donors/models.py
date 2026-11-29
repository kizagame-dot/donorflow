from django.db import models

class Donor(models.Model):

    STATUS_CHOICES = {
        "Active": "Active",
        "Inactive": "Inactive",
    }

    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=32, blank=True)
    address = models.CharField(max_length=100, blank=True)
    date_subscription = models.DateField(auto_now_add=True)

    status = models.CharField(max_length=9,choices=STATUS_CHOICES,default='Active')


    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    
