from django.shortcuts import render
from rest_framework import viewsets
from .models import Marriage, DocumentMariage, Personnes
from .serializer import MariageSerializer, DocumentMariageSerializer, PersonnesSerializer


# Create your views here.
class MariageViewSet(viewsets.ModelViewSet):
    queryset = Marriage.objects.all()
    lookup_field='id'
    
    def get_serializer_class(self):
        if self.request.method in ['GET']:
            return MariageReadSerializer
        return MariageSerializer

class DocumentMariageViewSet(viewsets.ModelViewSet):
    queryset = DocumentMariage.objects.all()
    serializer_class = DocumentMariageSerializer
    lookup_field='id'

class PersonnesViewSet(viewsets.ModelViewSet):
    queryset = Personnes.objects.all()
    serializer_class = PersonnesSerializer
    lookup_field='id'
    
