from functools import wraps

from allauth.core.exceptions import ImmediateHttpResponse
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.conf import settings
from django.contrib.auth.views import redirect_to_login
from django.http import HttpResponseForbidden


def normalize(email):
    return str(email or '').strip().casefold()


def forbidden():
    return HttpResponseForbidden('Esta conta Google não está autorizada a acessar o Editor Social.')


class GoogleAllowlistAdapter(DefaultSocialAccountAdapter):
    def pre_social_login(self, request, sociallogin):
        account = sociallogin.account
        email = normalize(account.extra_data.get('email'))
        if (account.provider != 'google' or email not in settings.EDITOR_ALLOWED_EMAILS
                or not any(address.verified and normalize(address.email) == email
                           for address in sociallogin.email_addresses)):
            raise ImmediateHttpResponse(forbidden())


def team_required(view):
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path(), settings.LOGIN_URL)
        verified = {normalize(email) for email in request.user.emailaddress_set.filter(verified=True).values_list('email', flat=True)}
        google = {normalize(data.get('email')) for data in request.user.socialaccount_set.filter(provider='google').values_list('extra_data', flat=True)}
        if not request.user.is_active or not (verified & google & settings.EDITOR_ALLOWED_EMAILS):
            return forbidden()
        return view(request, *args, **kwargs)
    return wrapped
