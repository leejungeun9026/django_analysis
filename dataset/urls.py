from django.urls import path
from . import views

app_name='dataset'

urlpatterns = [
  path('', views.home, name='home'),
  path('dashboard/', views.dashboard, name='dashboard'),
  path('ttest_upload/', views.ttest_upload, name='ttest_upload'),
]