from django.shortcuts import render
from django.http import JsonResponse
from .models import PlanespagosProducto

# Create your views here.
def Index(request):
    return render(request, "index.html")


def ajax(request):
    return render(request, "ajax.html")

def contenido_ajax(request, opcion):
    data = {}
    if opcion == "home":
        data["html"] = "<h2>Bienvenido al Home</h2><p>Contenido cargado con Ajax.</p>"
    elif opcion == "productos":
        data["html"] = "<h2>Productos</h2><ul><li>Producto A</li><li>Producto B</li></ul>"
    elif opcion == "contacto":
        data["html"] = "<h2>Contacto</h2><p>Formulario de contacto aquí...</p>"
    else:
        data["html"] = "<p>Opción no encontrada</p>"
    return JsonResponse(data)

def api_productos(request):
    data = list(
        PlanespagosProducto.objects.values("idproducto", "nombre", "descripcion", "iestado")
    )
    # DataTables espera un objeto con "data": [...]
    return JsonResponse({"data": data})

def productos_dt(request):
    return render(request, "productos_dt.html")



