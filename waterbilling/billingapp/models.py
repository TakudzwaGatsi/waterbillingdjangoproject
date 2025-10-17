from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

class User(AbstractUser):
    firstname=models.CharField(max_length=500,blank=True)
    lastname=models.CharField(max_length=500,blank=True)
    dob=models.DateField(blank=True,null=True)
    phone=models.IntegerField(blank=True,null=True)
    address=models.CharField(max_length=200,blank=True,null=True)
    province=models.CharField(max_length=200,blank=True,null=True)
    location=models.CharField(max_length=200,blank=True,null=True)
    meter_number=models.CharField(max_length=50)
    companyfield=models.BooleanField(default=False)
    profile_image=models.ImageField(upload_to='profile',default='profile/myprof.png')

class Billing(models.Model):
    client=models.ForeignKey(User,on_delete=models.CASCADE,related_name='clt')
    availablekilo=models.FloatField(default=0.0)
    date=models.DateField(blank=True,null=True,default=timezone.now)
    amountpaid=models.FloatField(blank=True,null=True)
    receiptno=models.CharField(max_length=200)
    purchasedkilo=models.FloatField(blank=True,null=True)
    newkilos=models.FloatField(blank=True,null=True)

class Meter(models.Model):
    owner=models.ForeignKey(User,on_delete=models.CASCADE,related_name='own')
    meter_number=models.CharField(max_length=50)
    availablekilo=models.FloatField()
    date=models.DateField(blank=True,null=True,default=timezone.now)


class Rates(models.Model):
     amountofkilos=models.IntegerField()
     price=models.FloatField()


class BankAccount(models.Model):
      balance=models.FloatField()





   