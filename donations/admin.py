from django.contrib import admin
from .models import Donation


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ("donor", "amount", "payment_method", "payment_status", "date_donation")
    list_filter = ("payment_status", "payment_method", "date_donation")
    search_fields = ("donor__first_name", "donor__last_name", "donor__email", "commentary")