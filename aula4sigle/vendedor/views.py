from django.http import JsonResponse, HttpResponseNotAllowed

from .models import vendedor

# Create your views here.
def listar_vendedor(request):
    if request.method != "GET":

        return HttpResponseNotAllowed(["GET"])

    vendedor= vendedor.objects.all().order_by('nome').valeus('idade','nome','email','ativo')

    return JsonResponse(list(vendedor), safe=False)