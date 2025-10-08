from django.urls import path
from . import views as home_views

urlpatterns = [

    path('',home_views.home, name='home'),
    path('school-home/',home_views.school_home,name='school_home')
]
