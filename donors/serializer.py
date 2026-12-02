from rest_framework import serializers
from .models import Donor
from donations.serializer import DonationListSerializer 

class BaseDonorSerializer(serializers.ModelSerializer):
    def validate_email(self, email): 
        return email.strip().lower()


class DonorListSerializer(BaseDonorSerializer):
    class Meta:
        model = Donor
        fields = ["id",
                  "first_name",
                  "last_name",
                  "status"
        ]


class DonorDetailSerializer(BaseDonorSerializer):
    donations = DonationListSerializer(many=True,read_only=True)

    class Meta:
        model = Donor
        fields = ["id",
                  "first_name",
                  "last_name",
                  "status",
                  "email",
                  "phone_number",
                  "address",
                  "date_subscription",
                  "donations"
        ]

        read_only_fields = ["id", "date_subscription"]

        


