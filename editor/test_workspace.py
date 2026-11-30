from allauth.account.models import EmailAddress
from allauth.core.exceptions import ImmediateHttpResponse
from allauth.socialaccount.models import SocialAccount, SocialLogin
from django.contrib.auth import get_user_model
from django.test import RequestFactory, TestCase, override_settings


@override_settings(EDITOR_ALLOWED_EMAILS={'um@example.test', 'dois@example.test', 'naoverificado@example.test'})
class WorkspaceTests(TestCase):
    def member(self, address, verified=True):
        user = get_user_model().objects.create_user(address, email=address)
        EmailAddress.objects.create(user=user, email=address, verified=verified, primary=True)
        SocialAccount.objects.create(user=user, provider='google', uid=address, extra_data={'email': address, 'email_verified': verified})
        return user

    def test_shared_campaign_and_both_piece_types(self):
        self.client.force_login(self.member('um@example.test'))
        response = self.client.post('/campanhas/nova/', {'name': 'Junho', 'subject': 'Acordeon', 'audience': 'Iniciantes', 'goal': 'Ensinar'})
        self.assertEqual(response.status_code, 302)
        campaign = response.url
        projects = []
        for kind in ('video', 'image'):
            response = self.client.post(campaign + 'projetos/novo/', {'name': kind, 'kind': kind, 'channels': ['instagram', 'youtube'], 'ratios': ['9:16', '16:9']})
            self.assertEqual(response.status_code, 302)
            projects.append(response.url)
        self.client.force_login(self.member('dois@example.test'))
        self.assertContains(self.client.get(campaign), 'Iniciantes')
        for url in projects:
            self.assertContains(self.client.get(url), '16:9')

    def test_direct_preview_checks_access_before_lookup(self):
        url = '/projetos/999/previa/'
        self.assertEqual(self.client.get(url).status_code, 302)
        for user in (self.member('fora@example.test'), self.member('naoverificado@example.test', False)):
            self.client.force_login(user)
            self.assertEqual(self.client.get(url).status_code, 403)
        self.client.force_login(self.member('um@example.test'))
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_briefing_is_required(self):
        self.client.force_login(self.member('um@example.test'))
        response = self.client.post('/campanhas/nova/', {'name': 'Junho'})
        self.assertContains(response, 'Este campo é obrigatório.')

    def test_oauth_adapter_rejects_unverified_or_unlisted_identity(self):
        from .access import GoogleAllowlistAdapter
        request = RequestFactory().get('/')
        adapter = GoogleAllowlistAdapter(request)
        for address, verified, allowed in [('um@example.test', True, True), ('um@example.test', False, False), ('fora@example.test', True, False)]:
            login = SocialLogin(account=SocialAccount(provider='google', extra_data={'email': address}), email_addresses=[EmailAddress(email=address, verified=verified)])
            if allowed:
                adapter.pre_social_login(request, login)
            else:
                with self.assertRaises(ImmediateHttpResponse) as result:
                    adapter.pre_social_login(request, login)
                self.assertEqual(result.exception.response.status_code, 403)
