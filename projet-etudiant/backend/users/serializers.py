from rest_framework import serializers
from .models import CustomUser
from django.contrib.auth import authenticate

# Serializer pour l'inscription
class RegisterSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(write_only=True, label="Confirmez le mot de passe")

    class Meta:
        model = CustomUser
        fields = ['email', 'last_name', 'first_name', 'phone', 'password', 'password2']
        extra_kwargs = {
            'password': {'write_only': True},
            'email': {'error_messages': {'unique': "Un utilisateur avec cet e-mail existe déjà."}}
        }

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError("Les mots de passe ne correspondent pas")
        return data

    def create(self, validated_data):
        validated_data.pop('password2')  # On retire password2 avant la création
        return CustomUser.objects.create_user(**validated_data)


# Serializer pour la connexion
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(email=data['email'], password=data['password'])
        if not user:
            raise serializers.ValidationError("Email ou mot de passe incorrect")
        return user
    
# Serializer pour le profil utilisateur connecté
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'first_name', 'last_name', 'phone']