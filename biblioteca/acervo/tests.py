from django.test import TestCase
from django.urls import reverse

from .models import Livro


class ListaLivrosTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        Livro.objects.create(
            titulo='Dom Casmurro', autor='Machado de Assis', ano=1899,
            tipo_acervo='fisico', categoria='800',
        )
        Livro.objects.create(
            titulo='Cosmos', autor='Carl Sagan', ano=1980,
            tipo_acervo='digital', categoria='500',
        )

    def titulos(self, **filtros):
        resposta = self.client.get(reverse('lista'), filtros)
        self.assertEqual(resposta.status_code, 200)
        return {livro.titulo for livro in resposta.context['livros']}

    def test_lista_todos_sem_filtro(self):
        self.assertEqual(self.titulos(), {'Dom Casmurro', 'Cosmos'})

    def test_filtra_por_nome(self):
        self.assertEqual(self.titulos(nome='casmurro'), {'Dom Casmurro'})

    def test_filtra_por_tipo(self):
        self.assertEqual(self.titulos(tipo='digital'), {'Cosmos'})

    def test_filtra_por_categoria(self):
        self.assertEqual(self.titulos(categoria='800'), {'Dom Casmurro'})

    def test_combina_filtros(self):
        self.assertEqual(self.titulos(tipo='fisico', categoria='500'), set())

    def test_mostra_nomes_de_tipo_e_categoria(self):
        resposta = self.client.get(reverse('lista'), {'nome': 'Cosmos'})
        self.assertContains(resposta, '<span class="badge">Digital</span>', html=True)
        self.assertContains(resposta, '<span class="badge">500 – Ciências Puras</span>', html=True)


class NovoLivroTests(TestCase):
    dados = {
        'titulo': 'Vidas Secas', 'autor': 'Graciliano Ramos', 'ano': 1938,
        'tipo_acervo': 'fisico', 'categoria': '800',
    }

    def test_abre_formulario(self):
        self.assertEqual(self.client.get(reverse('novo')).status_code, 200)

    def test_cadastra_e_volta_para_a_lista(self):
        resposta = self.client.post(reverse('novo'), self.dados)
        self.assertRedirects(resposta, reverse('lista'))
        livro = Livro.objects.get()
        self.assertEqual((livro.titulo, livro.tipo_acervo, livro.categoria), ('Vidas Secas', 'fisico', '800'))

    def test_recusa_categoria_inexistente(self):
        resposta = self.client.post(reverse('novo'), {**self.dados, 'categoria': '999'})
        self.assertEqual(resposta.status_code, 200)
        self.assertIn('categoria', resposta.context['form'].errors)
        self.assertFalse(Livro.objects.exists())
