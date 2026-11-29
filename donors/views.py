from rest_framework import viewsets
from .models import Donor
from .serializer import DonorListSerializer, DonorDetailSerializer

class DonorViewSet(viewsets.ModelViewSet):
    queryset = Donor.objects.all()

    def get_serializer_class(self):
        if self.action == "list":
            return DonorListSerializer
        return DonorDetailSerializer
