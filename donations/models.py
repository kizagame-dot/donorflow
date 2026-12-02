from decimal import Decimal

from django.db import models
from django.core.validators import MinValueValidator

from donors.models import Donor, CheckConstraint, Q


class Donation(models.Model):

    class Meta:
        constraints = [
            CheckConstraint(
                condition=Q(amount__gte=Decimal("0.01")),
                name="donation_amount_gte_0_0_01",
            )
        ]


    PAYMENT_STATUS_CHOICE = {
        'Pending' : 'Pending', 
        'Failed': 'Failed',
        'Completed': 'Completed',
    }

    PAYMENT_METHOD_CHOICE = {
        'Card': 'Card',
        'Cash': 'Cash',
        'Cheque': 'Cheque',
    }
    

    donor = models.ForeignKey(
        Donor,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="donations"
        )
    
    amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    date_donation =  models.DateField(auto_now_add=True)
    payment_method = models.CharField(max_length=24 , choices=PAYMENT_METHOD_CHOICE)
    payment_status = models.CharField(max_length=24 , choices=PAYMENT_STATUS_CHOICE)
    commentary = models.CharField(max_length=250, blank=True)


    def __str__(self):
        donor_label = str(self.donor) if self.donor is not None else "Donor erased !"
        return f"{self.donor}  --- {self.amount}  -- {self.date_donation}"