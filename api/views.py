from django.http import JsonResponse
from rest_framework import status, viewsets
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Auteur, Livre, ProfilLecteur, Tag
from .permissions import EstProprietaireOuReadOnly
from .serializers import (
    AuteurSerializer,
    LivreSerializer,
    ProfilLecteurSerializer,
    TagSerializer,
)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def liste_favoris(request):
    profil, _ = ProfilLecteur.objects.get_or_create(user=request.user)
    serializer = LivreSerializer(profil.livres_favoris.all(), many=True)
    return Response(serializer.data)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def ajouter_favori(request):
    profil, _ = ProfilLecteur.objects.get_or_create(user=request.user)
    livre_id = request.data.get("livre_id")

    try:
        livre = Livre.objects.get(id=livre_id)
    except (Livre.DoesNotExist, TypeError, ValueError):
        return Response(
            {"erreur": "Livre introuvable."},
            status=status.HTTP_404_NOT_FOUND,
        )

    profil.livres_favoris.add(livre)
    return Response({"message": "Livre ajouté aux favoris"})


class ProfilView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profil, _ = ProfilLecteur.objects.get_or_create(user=request.user)
        serializer = ProfilLecteurSerializer(profil)
        return Response(serializer.data)

    def put(self, request):
        profil, _ = ProfilLecteur.objects.get_or_create(user=request.user)
        serializer = ProfilLecteurSerializer(profil, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(
            {
                "erreur": "Données de profil invalides",
                "details": serializer.errors,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )


class AuteurViewSet(viewsets.ModelViewSet):
    queryset = Auteur.objects.all()
    serializer_class = AuteurSerializer


class LivreViewSet(viewsets.ModelViewSet):
    queryset = Livre.objects.all()
    serializer_class = LivreSerializer
    permission_classes = [EstProprietaireOuReadOnly]

    @action(detail=True, methods=["post"])
    def emprunter(self, request, pk=None):
        livre = self.get_object()
        if not livre.disponible:
            return Response(
                {
                    "erreur": "Livre non disponible",
                    "details": f"{livre.titre} est déjà emprunté.",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        livre.disponible = False
        livre.save()
        return Response(
            {"message": f"Livre '{livre.titre}' emprunté avec succès"}
        )


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer


def home(request):
    return JsonResponse(
        {
            "message": "Bibliothèque API - DRF ready",
            "endpoints": ["/auteurs/", "/livres/", "/tags/", "/profil/"],
        }
    )
