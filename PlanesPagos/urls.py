from django.urls import path
from PlanesPagos import views

urlpatterns = [
    path('', views.Index, name="index"),
    path("ajax/", views.ajax, name="ajax"),
    path("contenido/<str:opcion>/", views.contenido_ajax, name="contenido_ajax"),

    path("api/productos/", views.api_productos, name="api_productos"),
    path("productos/", views.productos_dt, name="productos_dt"),


    
]