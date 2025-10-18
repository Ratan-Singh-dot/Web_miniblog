"""
URL configuration for RS_Project_5 project.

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
from miniblog import views

urlpatterns = [
# Static URL's
    path('admin/', admin.site.urls),
    path('',views.homeFunction,name='home'),
    path('about/',views.aboutFunction,name='about'),
    path('contact/',views.contactFunction,name='contact'),
    path('dashboard/',views.dashboardFunction,name='dashboard'),
    path('login/',views.loginFunction,name='login'),
    path('signup/',views.signupFunction,name='signup'),
    path('logout/',views.logoutFunction,name='logout'),
    path('addpost/',views.add_post,name='addpost'),
# Dynamic URL's 
    path('update/<int:id>/',views.update_post,name='updatepost'),
    path('delete/<int:id>/',views.delete_post,name='deletepost'),
]
