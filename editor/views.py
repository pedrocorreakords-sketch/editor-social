from django.conf import settings
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_safe
from django.db import transaction

from .access import team_required
from .forms import CampaignForm, ProjectForm
from .models import Campaign, Project


def login_page(request):
    return render(request, 'editor/login.html', {'google_configured': settings.EDITOR_GOOGLE_CONFIGURED})


def workspace(request, **context):
    return render(request, 'editor/workspace.html', {'campaigns': Campaign.objects.prefetch_related('projects'), **context})


@never_cache
@team_required
def home(request):
    return workspace(request)


@never_cache
@team_required
def campaign_new(request):
    form = CampaignForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        campaign = form.save(commit=False)
        campaign.created_by = request.user
        campaign.save()
        return redirect('editor:campaign', campaign_id=campaign.pk)
    return workspace(request, form=form, mode='campanha')


@never_cache
@team_required
def campaign_view(request, campaign_id):
    return workspace(request, campaign=get_object_or_404(Campaign, pk=campaign_id))


@never_cache
@team_required
def campaign_assets(request, campaign_id):
    return workspace(request, campaign=get_object_or_404(Campaign, pk=campaign_id), mode='assets')


@never_cache
@team_required
def project_new(request, campaign_id):
    campaign = get_object_or_404(Campaign, pk=campaign_id)
    form = ProjectForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        with transaction.atomic():
            project = form.save(commit=False)
            project.campaign = campaign
            project.created_by = request.user
            project.save()
            form.save_m2m()
        return redirect('editor:project', project_id=project.pk)
    return workspace(request, campaign=campaign, form=form, mode='projeto')


@never_cache
@team_required
def project_view(request, project_id):
    project = get_object_or_404(Project.objects.select_related('campaign'), pk=project_id)
    return workspace(request, campaign=project.campaign, project=project)


@never_cache
@team_required
@require_safe
def preview(request, project_id):
    get_object_or_404(Project, pk=project_id)
    raise Http404('Este projeto ainda não tem prévia.')
