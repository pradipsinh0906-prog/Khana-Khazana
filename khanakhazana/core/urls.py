from django.urls import path
from core.views import home, menu, tracking, contact, reservation

urlpatterns = [
    path('', home, name='home'),
    path('menu/', menu, name='menu'),
    path('order-track/', tracking, name='track'),
    path('contact/', contact, name='contact'),
    path('reservation/', reservation, name='reservation'),
    
]