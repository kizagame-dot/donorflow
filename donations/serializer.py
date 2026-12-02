from rest_framework import serializers
from .models import Donation
from decimal import Decimal


class BaseDonationSerializer(serializers.ModelSerializer):
    
    donor_full_name = serializers.SerializerMethodField(read_only=True)

    def get_donor_full_name(self,obj):
        if obj.donor is None:
            return "donor_full_name : donor erased"
        return str(obj.donor)

    def validate_amount(self, amount):
        if amount < Decimal("0.01"):
            raise serializers.ValidationError("amount : invalid amount")
        return amount
    
    def validate_donor(self, donor):
        if donor is None:
            return donor
        
        if getattr(donor, "status", "").strip().lower() == "inactive":
            raise serializers.ValidationError("donor_full_name : The donator is inactive")
        return donor

    



class DonationListSerializer(BaseDonationSerializer):
    class Meta:
        model = Donation
        fields = ["id",
                  "donor_full_name",
                  "amount",
                  "payment_status",
        ]



class DonationDetailSerializer(BaseDonationSerializer):
    class Meta:
        model = Donation
        fields = [
            "id",
            "donor",
            "donor_full_name",
            "amount",
            "payment_method",
            "payment_status",
            "commentary",
            "date_donation",
        ]

        read_only_fields = ["id", "date_donation"]

        