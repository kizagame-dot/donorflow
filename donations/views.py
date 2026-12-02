from datetime import date as d
from decimal import Decimal, InvalidOperation
from rest_framework import viewsets
from rest_framework.exceptions import ValidationError

from .models import Donation
from .serializer import DonationListSerializer, DonationDetailSerializer

class DonationViewSet(viewsets.ModelViewSet):
    

    def get_queryset(self):
        queryset = Donation.objects.select_related("donor").order_by("-date_donation","id")

        min_amount = self.request.query_params.get('min_amount')
        max_amount = self.request.query_params.get('max_amount')

        date = self.request.query_params.get('date_donation')

        status = self.request.query_params.get('payment_status')

        if min_amount is not None and max_amount is not None:
            if not min_amount < max_amount:
                raise ValidationError({"min_amount ,max_amount : Invalide value"}) 

        if min_amount is not None:
            try:
                queryset = queryset.filter(amount__gte=Decimal(min_amount))
            except InvalidOperation:
                raise ValidationError({"min_amount: Invalid value"})

        if max_amount is not None:
            try:
                queryset = queryset.filter(amount__lte=Decimal(max_amount))
            except InvalidOperation:
                raise ValidationError({"max_amount : Invalid value"})

        if date is not None:
            try:
                parsed_date = d.fromisoformat(date)
            except ValueError:
                raise ValidationError({"date_donation - wrong format : AAAA-MM-JJ"})
            queryset = queryset.filter(date_donation=parsed_date)

        if status:
            queryset = queryset.filter(payment_status=status)
            
        return queryset
    
    def get_serializer_class(self):
        if self.action == "list":
            return DonationListSerializer
        return DonationDetailSerializer
    
    

