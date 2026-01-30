"""
URL configuration for FreshShop project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from my_FreshApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('form/',views.form,name='form'),
    path('stud_list/',views.stud_list,name='stud_list'),
    path('edit/<int:pk>/',views.edit,name='edit'),
    path('delete/<int:pk>/', views.delete_stud, name='delete'),
    path('',views.todo,name='todo'),
    path('completed/<int:pk>/', views.completed, name='completed'),
]
