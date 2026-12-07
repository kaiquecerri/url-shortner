from django.contrib.auth.models import User
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from .models import Url


# os testes não precisam do manifesto do collectstatic
@override_settings(STORAGES={
    'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
    'staticfiles': {'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage'},
})
class UrlAccessControlTests(TestCase):
    def setUp(self):
        self.dono = User.objects.create_user('dono', password='senha-de-teste-123')
        self.outro = User.objects.create_user('outro', password='senha-de-teste-123')
        self.url = Url.objects.create(
            name='Exemplo', original_url='exemplo.com',
            shortned_url='abc', owner=self.dono,
        )

    def test_dono_pode_editar(self):
        self.client.login(username='dono', password='senha-de-teste-123')
        resp = self.client.get(reverse('edit_url', args=['abc']))
        self.assertEqual(resp.status_code, 200)

    def test_outro_usuario_nao_edita(self):
        self.client.login(username='outro', password='senha-de-teste-123')
        resp = self.client.get(reverse('edit_url', args=['abc']))
        self.assertEqual(resp.status_code, 404)

    def test_outro_usuario_nao_exclui(self):
        self.client.login(username='outro', password='senha-de-teste-123')
        resp = self.client.post(reverse('delete_url', args=['abc']))
        self.assertEqual(resp.status_code, 404)
        self.assertTrue(Url.objects.filter(shortned_url='abc').exists())

    def test_dono_pode_excluir(self):
        self.client.login(username='dono', password='senha-de-teste-123')
        self.client.post(reverse('delete_url', args=['abc']))
        self.assertFalse(Url.objects.filter(shortned_url='abc').exists())

    def test_excluir_por_get_nao_apaga(self):
        self.client.login(username='dono', password='senha-de-teste-123')
        resp = self.client.get(reverse('delete_url', args=['abc']))
        self.assertEqual(resp.status_code, 405)
        self.assertTrue(Url.objects.filter(shortned_url='abc').exists())

    def test_excluir_sem_csrf_e_recusado(self):
        client = Client(enforce_csrf_checks=True)
        client.login(username='dono', password='senha-de-teste-123')
        resp = client.post(reverse('delete_url', args=['abc']))
        self.assertEqual(resp.status_code, 403)
        self.assertTrue(Url.objects.filter(shortned_url='abc').exists())

    def test_home_usa_formulario_para_apagar(self):
        self.client.login(username='dono', password='senha-de-teste-123')
        html = self.client.get(reverse('home')).content.decode()
        self.assertIn('csrfmiddlewaretoken', html)
        self.assertNotIn('href="' + reverse('delete_url', args=['abc']) + '"', html)

    def test_link_inexistente_da_404(self):
        self.client.login(username='dono', password='senha-de-teste-123')
        self.assertEqual(self.client.get(reverse('edit_url', args=['nao-existe'])).status_code, 404)
        self.assertEqual(self.client.get(reverse('acess_url', args=['nao-existe'])).status_code, 404)

    def test_redirecionamento_publico_adiciona_https(self):
        resp = self.client.get(reverse('acess_url', args=['abc']))
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp['Location'], 'https://exemplo.com')
