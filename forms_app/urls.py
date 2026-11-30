from django.urls import path
from . import views

app_name = 'forms_app'

urlpatterns = [
    path('contatti/', views.contatti, name='contatti'),
]