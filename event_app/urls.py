
from django.urls import path
from event_app.views import *
urlpatterns = [
    path('',signupPage, name = 'signupPage'),
    path('loginPage/', loginPage , name='loginPage'),
    path('logoutPage/',logoutPage, name='logoutPage'),
    path('homePage/',homePage , name='homePage'),
    path('homeView/<str:id>/', homeView, name='homeView'),
    path('eventListPage/', eventListPage , name='eventListPage'),
    path('eventAddPage/', eventAddPage , name='eventAddPage'),
    
    path('eventDelete/<str:id>/', eventDelete , name='eventDelete'),
    path('eventUpdate/<str:id>/', eventUpdate , name='eventUpdate'),
    
]
