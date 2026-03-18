"""
URL configuration for job_listing project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from job import views

app_name = 'job'
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.Home.as_view(), name='home'),
    path('adminhome/', views.AdminHome.as_view(), name='ahome'),
    path('uhome/', views.UserHome.as_view(), name='uhome'),
    path('addjob/', views.Addjob.as_view(), name='addjob'),
    path('updatejob/<int:id>', views.Updatejob.as_view(), name='updatejob'),
    path('deletejob/<int:id>', views.Deletejob.as_view(), name='deletejob'),
    path('viewjob/', views.Viewjob.as_view(), name='viewjob'),
    path('register/', views.Register.as_view(), name='register'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),

]

