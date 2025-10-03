
from django.urls import path

from . import views


urlpatterns = [

path('vendedor/', views.listar_vendedor, name='listar_vendedor'),

]