from django.shortcuts import render
from .models import Produto

def index(request):
    produtos = Produto.objects.all() # Busca o produto que você cadastrou
    return render(request, 'catalogo/index.html', {'produtos': produtos})
