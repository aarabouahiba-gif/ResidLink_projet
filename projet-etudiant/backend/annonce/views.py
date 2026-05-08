from rest_framework import generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django.shortcuts import get_object_or_404
from .models import InformationAnnonce
from .serializers import InformationAnnonceSerializer


class InformationAnnonceListCreateView(generics.ListCreateAPIView):
    queryset = InformationAnnonce.objects.all().order_by('-date_creation')
    serializer_class = InformationAnnonceSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


@api_view(['GET'])
def annonces_populaires(request):
    annonces = InformationAnnonce.objects.order_by('-vues')[:6]
    serializer = InformationAnnonceSerializer(annonces, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def detail_annonce(request, id):
    annonce = get_object_or_404(InformationAnnonce, id=id)
    annonce.vues += 1
    annonce.save()
    serializer = InformationAnnonceSerializer(annonce)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def creer_annonce(request):
    serializer = InformationAnnonceSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response({"message": "Votre annonce est créée avec succès"}, status=201)
    return Response(serializer.errors, status=400)


@api_view(['GET'])
def rechercher_annonces(request):
    quartier = request.GET.get('quartier', None)
    if quartier:
        annonces = InformationAnnonce.objects.filter(quartier__icontains=quartier).order_by('-date_creation')
    else:
        annonces = InformationAnnonce.objects.all().order_by('-date_creation')
    serializer = InformationAnnonceSerializer(annonces, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def annonces_utilisateur(request):
    annonces = InformationAnnonce.objects.filter(user=request.user).order_by('-date_creation')
    serializer = InformationAnnonceSerializer(annonces, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def toutes_annonces(request):
    annonces = InformationAnnonce.objects.all().order_by('-date_creation')
    paginator = PageNumberPagination()
    paginator.page_size = 5
    result_page = paginator.paginate_queryset(annonces, request)
    serializer = InformationAnnonceSerializer(result_page, many=True)
    return paginator.get_paginated_response(serializer.data)


@api_view(['GET'])
def obtenir_telephone(request, id):
    annonce = get_object_or_404(InformationAnnonce, id=id)
    return Response({"telephone": annonce.numTelephone})


@api_view(['GET'])
def annonces_par_type(request):
    type_annonce = request.GET.get('type', None)
    if type_annonce in ['logement', 'colocation']:
        annonces = InformationAnnonce.objects.filter(type=type_annonce).order_by('-date_creation')
    else:
        annonces = InformationAnnonce.objects.all().order_by('-date_creation')
    serializer = InformationAnnonceSerializer(annonces, many=True)
    return Response(serializer.data)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def supprimer_annonce(request, id):
    annonce = get_object_or_404(InformationAnnonce, id=id)
    if annonce.user != request.user:
        return Response({"error": "Non autorisé"}, status=403)
    annonce.delete()
    return Response({"message": "Annonce supprimée avec succès"})