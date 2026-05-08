from rest_framework import serializers
from .models import InformationAnnonce


class InformationAnnonceSerializer(serializers.ModelSerializer):

    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = InformationAnnonce

        fields = [
            "id",
            "user",
            "titre",
            "quartier",
            "description",
            "type",
            "prix_vente",
            "image1",
            "image2",
            "image3",
            "vues",
            "date_creation",
        ]
