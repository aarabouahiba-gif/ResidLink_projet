from django.urls import path
from .views import (
    InformationAnnonceListCreateView,
    annonces_populaires,
    detail_annonce,
    creer_annonce,
    rechercher_annonces,
    annonces_utilisateur,
    toutes_annonces,
    obtenir_telephone,
    annonces_par_type,
    supprimer_annonce,
)

urlpatterns = [
    path("annonces/", InformationAnnonceListCreateView.as_view(), name="annonces"),
    path("annonces/populaires/", annonces_populaires, name="annonces_populaires"),
    path("annonces/rechercher/", rechercher_annonces, name="rechercher_annonces"),
    path("annonces/moi/", annonces_utilisateur, name="annonces_utilisateur"),
    path("annonces/toutes/", toutes_annonces, name="toutes_annonces"),
    path("annonces/filtrer/", annonces_par_type, name="annonces_par_type"),

    # ✅ routes fixes avant les routes avec <int:id>
    path("annonce/creer/", creer_annonce, name="creer_annonce"),
    path("annonce/<int:id>/supprimer/", supprimer_annonce),

    # ✅ routes avec <int:id> en dernier
    path("annonce/<int:id>/telephone/", obtenir_telephone, name="obtenir_telephone"),
    path("annonce/<int:id>/", detail_annonce, name="detail_annonce"),
]