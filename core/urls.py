from django.contrib import admin
from django.urls import path, include # Verifique se o 'include' está aqui

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('catalogo.urls')), # Esta linha busca o arquivo que você criou acima
]