from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import (
    AuteurViewSet,
    LivreViewSet,
    ProfilView,
    TagViewSet,
    ajouter_favori,
    home,
)

router = DefaultRouter()
router.register("auteurs", AuteurViewSet)
router.register("livres", LivreViewSet)
router.register("tags", TagViewSet)

urlpatterns = [
    path("", home, name="api-home"),
    path("", include(router.urls)),
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("profil/", ProfilView.as_view(), name="profil"),
    path("profil/favoris/", ajouter_favori, name="ajouter-favori"),
]
