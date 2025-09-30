"""
URL configuration for mysite project.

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
from dashboard.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name="index"),
    path('table/', table, name="table"),
    path('chart/', chart, name="chart"),
    path('signin/', signin, name="signin"),
    path('signup/', signup, name="signup"),
    path('form/', form, name="form"),
    path('widget/', widget, name="widget"),
    path('typography/', typography, name="typography"),
    path('element/', element, name="element"),
    path('button/', button, name="button"),
    path('blank/', blank, name="blank"),
    path("admin-clients/",client_list, name="admin_clients"),


    
    # # Menu pages
    # path("elements/",element_page, name="elements"),
    # path("widgets/",widget_page, name="widgets"),
    # path("forms/",form_page, name="forms"),
    # path("tables/",table_page, name="tables"),
    # path("charts/",chart_page, name="charts"),

    # # Pages dropdown
    # path("signin/",signin_page, name="signin"),
    # path("signup/",signup_page, name="signup"),
    # path("blank/",blank_page, name="blank"),
    # path("404/",error_404_page, name="error_404"),
]

