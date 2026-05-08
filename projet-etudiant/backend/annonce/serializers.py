from rest_framework import serializers
from .models import InformationAnnonce

class InformationAnnonceSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = InformationAnnonce
        exclude = ['numeroTel']
