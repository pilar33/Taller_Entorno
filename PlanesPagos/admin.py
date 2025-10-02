from django.contrib import admin
from PlanesPagos.models import PlanespagosProducto

# Register your models here.
# @admin.register(producto)
# class ProductosAdmin(admin.ModelAdmin):
#     list_display = ["idproducto","nombre","descripcion","iEstado"]

@admin.register(PlanespagosProducto)
class ProductosAdmin(admin.ModelAdmin):
    list_display  = ["idproducto", "nombre", "iestado"]          # tabla más legible
    search_fields = ["nombre", "descripcion"]                     # caja de búsqueda
    list_filter   = ["iestado"]                                   # filtros a la derecha
    ordering      = ["nombre"]                                    # orden por defecto
    list_per_page = 25                                            # paginado
    readonly_fields = []                                          # campos solo lectura (si aplica)
