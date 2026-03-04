from django.db import models

class Produto(models.Model):
    nome = models.CharField(max_length=200)
    descricao = models.TextField(verbose_name="Descrição")
    preco = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preço")
    estoque = models.IntegerField(default=0)
    imagem_url = models.URLField(max_length=500, blank=True, null=True) # Para usarmos links de imagens por enquanto
    criado_em = models.DateTimeField(auto_now_add=True)

    def __clstr__(self):
        return self.nome
    
