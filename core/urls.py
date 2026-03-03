from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('hakkimizda/', views.about, name='about'),
    path('hizmetler/', views.services, name='services'),
    path('hizmetler/<slug:slug>/', views.service_detail, name='service_detail'),
    path('projeler/', views.projects, name='projects'),
    path('projeler/<slug:slug>/', views.project_detail, name='project_detail'),
    path('iletisim/', views.contact, name='contact'),
    path('iletisim/gonder/', views.contact_submit, name='contact_submit'),
]
