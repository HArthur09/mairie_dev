from .models import Marriage, DocumentMariage, Personnes
from rest_framework import serializers

        
class MariageSerializer(serializers.HyperlinkedModelSerializer):
    DocumentMariage = serializers.HyperlinkedRelatedField(
        view_name='documentmariage-detail',
        queryset=DocumentMariage.objects.all(),
        lookup_field='id'
    )
    Personnes = serializers.HyperlinkedRelatedField(
        view_name='personnes-detail',
        queryset=Personnes.objects.all(),
        lookup_field='id'
    )
    
    class Meta:
        model = Marriage
        fields = '__all__'
        extra_kwargs = {
            'url': {'view_name': 'mariage-detail', 'lookup_field': 'id'}
        }

class DocumentMariageSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentMariage
        fields = '__all__'
        
class PersonnesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Personnes
        fields = '__all__'
        
class MariageReadSerializer(serializers.HyperlinkedModelSerializer):
    DocumentMariage = DocumentMariageSerializer()
    Personnes = PersonnesSerializer()
    
    
    class Meta:
        model = Marriage
        fields = '__all__'
        extra_kwargs = {
            'url': {'view_name': 'mariage-detail', 'lookup_field': 'id'}
        }