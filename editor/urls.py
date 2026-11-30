from django.urls import path
from . import views

app_name = 'editor'
urlpatterns = [
    path('', views.home, name='home'),
    path('entrar/', views.login_page, name='login'),
    path('campanhas/nova/', views.campaign_new, name='campaign-new'),
    path('campanhas/<int:campaign_id>/', views.campaign_view, name='campaign'),
    path('campanhas/<int:campaign_id>/assets/', views.campaign_assets, name='assets'),
    path('campanhas/<int:campaign_id>/projetos/novo/', views.project_new, name='project-new'),
    path('projetos/<int:project_id>/', views.project_view, name='project'),
    path('projetos/<int:project_id>/previa/', views.preview, name='preview'),
]
