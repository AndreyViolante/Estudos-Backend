from django.db import models


class Livro(models.Model):
    TIPO_CHOICES = [
        ('digital', 'Digital'),
        ('fisico', 'Físico'),
    ]

    # Classes principais da CDD (Classificação Decimal de Dewey)
    CATEGORIA_CHOICES = [
        ('000', '000 – Generalidades'),
        ('100', '100 – Filosofia'),
        ('200', '200 – Religião'),
        ('300', '300 – Ciências Sociais'),
        ('400', '400 – Linguística'),
        ('500', '500 – Ciências Puras'),
        ('600', '600 – Ciências Aplicadas'),
        ('700', '700 – Artes'),
        ('800', '800 – Literatura'),
        ('900', '900 – História'),
    ]

    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=200)
    ano = models.IntegerField()
    tipo_acervo = models.CharField(max_length=7, choices=TIPO_CHOICES, default='fisico')
    categoria = models.CharField(max_length=3, choices=CATEGORIA_CHOICES, default='000')

    def __str__(self):
        return self.titulo
