from django.urls import path
from . import views

urlpatterns = [
    path('', views.info, name="info"),
    path('<slug:news>', views.news_detail, name="new_detail"),
    path('contact/', views.contact , name="contact"),
    path('raqam/', views.raqam , name="raqam"),
    path('about/', views.about, name="about")
]