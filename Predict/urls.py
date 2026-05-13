from django.urls import path
from . import views

urlpatterns = [
    path('',          views.home,        name='home'),
    path('predict/',  views.predict,     name='predict'),
    path('history/',  views.history,     name='history'),
    path('api/predict/', views.api_predict, name='api_predict'),
]
