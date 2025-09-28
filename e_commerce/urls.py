"""
URL configuration for e_commerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from app import views as app
from app import formview as appview
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # path('admin/',app.admin),
    path('', app.admin),
    path('loginpage/', app.loginpage),
    path('adminimg/', app.adminimg),
    path('home/', app.home),
    path('about/', app.about),
    path('contact/', app.contact),
    path('product/', app.product),
    path('product_electronics/', app.product_electronics),
    path('product_kitchen/', app.product_kitchen),
    path('product_clothing/', app.product_clothing),
    path('product_groceries/', app.product_groceries),
    path('orders/', app.orders),
    path('electronics/', app.electronics),
    path('kitchenappliances/', app.kitchenappliances),
    path('clothing/', app.clothing),
    path('groceries/', app.groceries),
    path('adminrecords/', app.adminrecords),
    path('adminprofile/', app.adminprofile),
    path('adminupdate/', app.adminupdate),
    path('updateproduct/', appview.updateproduct),
    path('uploadproduct/', appview.uploadproduct),
    path('login/', appview.login),
    path('submitorder/', appview.submitorder),
    path('uploadproductimg/', appview.uploadproductimg),
    path('delete/', app.delete),



]
if settings.DEBUG:
    urlpatterns+= static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)


urlpatterns += staticfiles_urlpatterns()