from django.db import models
from users.models import CustomUser


class InformationAnnonce(models.Model):

    TYPE_CHOICES = [
        ("logement", "Logement"),
        ("colocation", "Colocation"),
    ]

    user = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="annonces"
    )

    titre = models.CharField(max_length=200)
    quartier = models.CharField(max_length=100)
    description = models.TextField()
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    numTelephone = models.CharField(max_length=20, blank=True, null=True)
    prix_vente = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    image1 = models.ImageField(upload_to="annonces/", blank=True, null=True)
    image2 = models.ImageField(upload_to="annonces/", blank=True, null=True)
    image3 = models.ImageField(upload_to="annonces/", blank=True, null=True)
    vues = models.IntegerField(default=0)

    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre