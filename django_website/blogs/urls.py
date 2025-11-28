from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='home'),
    path('blogs/', views.allblogs, name='allblogs'),
    path('blogs/<slug:blog>', views.blogposts, name='blogposts'),

]