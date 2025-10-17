from django.urls import path
from .import views

urlpatterns = [
     path('',views.home,name='home'),
     path('login/',views.userlogin,name='login'),
     path('logout/',views.userlogout,name='logout'),
     path('register/',views.register,name='register'),
     path('billsadmin/',views.billsadmin,name='billsadmin'),
     path('waterbills/',views.waterbills,name='waterbills'),
     path('paybill/',views.paybill,name='paybill'),
     path('bill/<int:id>',views.bill,name='bill'),
]