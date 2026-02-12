from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import categoriaViewSet, PeliculaViewSet
from .service_types_views import service_types_list_create, service_types_detail
from .pelicula_services_views import Pelicula_services_list_create, Pelicula_services_detail

router = DefaultRouter()
router.register(r"categorias", categoriaViewSet, basename="categorias")
router.register(r"Peliculas", PeliculaViewSet, basename="Peliculas")

urlpatterns = [
    # Mongo
    path("service-types/", service_types_list_create),
    path("service-types//", service_types_detail),
    path("Pelicula-services/", Pelicula_services_list_create),
    path("Pelicula-services//", Pelicula_services_detail),
]

urlpatterns += router.urls