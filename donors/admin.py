from django.contrib import admin

from .models import Donor

@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "status", "date_subscription")
    list_filter = ("status", "date_subscription")
    search_fields = ("first_name", "last_name", "email")

    