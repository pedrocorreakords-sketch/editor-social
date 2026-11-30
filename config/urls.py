from django.urls import include, path

urlpatterns = [path('', include('editor.urls')), path('contas/', include('allauth.urls'))]
