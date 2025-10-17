from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth import login,logout,authenticate
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.db.models import Q
from .forms import*
from .models import*
from django.http import HttpResponse
import os
import random

def home(request):
    return render(request,'home.html')


def userlogout(request):
    logout(request)
    return redirect('login')

def userlogin(request):
    if request.user.is_authenticated:
            return redirect('waterbills')
    else:
       if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            if user.companyfield==True:
                return  redirect('comp')
            elif user.is_superuser==True:
                 return redirect('billsadmin')
            return redirect('waterbills')
        else:
             messages.error(request, "Invalid username or password. Please try again.")
       
    return render(request,'login.html')


def register(request):
    form=UserForm()
    if request.method=='POST':
        form=UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    return render(request,'register.html',{'form':form})

def compreg(request):
    form=CompForm()
    if request.method=='POST':
        form=CompForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    return render(request,'compreg.html',{'form':form})


def billsadmin(request):
    rescount=User.objects.exclude(Q(is_superuser=True)).count()
    staffcount=User.objects.exclude(Q(is_superuser=False)).count()
    comps=User.objects.exclude(Q(is_superuser=True) | Q(companyfield=False)).count()
    clients=User.objects.exclude(Q(is_superuser=True) | Q(companyfield=True))
    return render(request,'billsadmin.html',{'rescount':rescount,'comps':comps,'clients':clients,'staffcount':staffcount})


def waterbills(request):
    rate=Rates.objects.get(price=5.0)
    bills=Billing.objects.filter(client=request.user)
    
    return render(request,'waterbills.html',{'rate':rate,'bills':bills})


def paybill(request):
    form=BillingForm()
    rate=Rates.objects.get(price=5.0)
    if request.method=='POST':
        purch=request.POST.get('purchasedkilo')
        amount=request.POST.get('amountpaid')
        rcpt=random.randint(1000000000,10000000000)
        newk=purch

        Billing.objects.create(client=request.user,amountpaid=amount,receiptno=rcpt,purchasedkilo=purch,newkilos=newk)

        return redirect('waterbills')
    return render(request,'paybill.html',{'form':form,'rate':rate})


def bill(request,id):
    bill=Billing.objects.get(id=id)
    return render(request,'bill.html',{'bill':bill})

