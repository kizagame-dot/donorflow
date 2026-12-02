from django.db import models, UniqueConstraint, Lower
 

class Donor(models.Model):

    class Meta:
        constraints =[
            UniqueConstraint(
                Lower("email"),
                name="unique_lower_email",
            )
        ]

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

    status = models.TextChoices(max_length=8,choices=STATUS_CHOICES,default='Active')

   

    def save(self, *args, **kwargs):
        if self.email:
            self.email = self.email.strip().lower()
        super().save(*args,**kwargs)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    
