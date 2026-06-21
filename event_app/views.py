from django.shortcuts import render, redirect
from event_app.models import *
from django.contrib.auth import login , logout , authenticate
from django.db.models import Q

def homePage(req):
    ev_data = EventModel.objects.all()
    data = req.GET.get('data')
    if data:
        ev_data = EventModel.objects.filter(
            Q(event_title__icontains = data)|
            Q(event_type__icontains = data)|
            Q(location__icontains = data)
        )
    context = {
       'ev_data': ev_data
       }
    return render(req, "home.html",context)
 
def homeView(req , id):
    data = EventModel.objects.get(id = id)
    context = {
        'data' : data
    }
    return render(req,'homeView.html',context) 

def signupPage(req):
    if req.method == 'POST':
        username = req.POST.get('username')
        full_name = req.POST.get('full_name')
        phone_number = req.POST.get('phone_number')
        email = req.POST.get('email')
        password = req.POST.get('password')
        password2 = req.POST.get('password2')
        
        if password == password2:
            EventUserModel.objects.create_user(
                username = username,
                full_name = full_name,
                phone_number = phone_number,
                email = email,
                password = password,
            )
            return redirect('loginPage')
        
    return render(req,'signup.html')

def loginPage(req):
    if req.method == 'POST':
        username = req.POST.get('username')
        password = req.POST.get('password')
        
        user = authenticate(username = username , password = password)
        
        if user:
            login(req,user) 
            return redirect('homePage')     
    return render(req,'login.html')

def logoutPage(req):
    logout(req)
    return redirect('loginPage')

# curd secsion-------
def eventListPage(req):
    ev_data = EventModel.objects.all()
    eventtype = req.GET.get('event_type')
    if eventtype:
        ev_data = EventModel.objects.filter(event_type = eventtype)
        
    else:
        ev_data = EventModel.objects.all()  
          
    context = {
        'ev_data': ev_data,
       
    }
    return render(req,'eventList.html',context)

def eventAddPage(req):
    if req.method == 'POST':
        event_title = req.POST.get('event_title')
        event_type = req.POST.get('event_type')
        event_description = req.POST.get('event_description')
        event_date = req.POST.get('event_date')
        status = req.POST.get('status')
        location = req.POST.get('location')
        created_at = req.POST.get('created_at')
        
        EventModel.objects.create(
            event_title = event_title,
            event_type = event_type,
            event_description = event_description,
            event_date = event_date,
            status = status,
            location = location,
            created_at = created_at,
        )
        return redirect('eventListPage')
        
    return render(req,'eventAdd.html')


def eventDelete(req,id):
    ev_data = EventModel.objects.get(id = id)
    ev_data.delete()
    return redirect('eventListPage')

def eventUpdate(req,id):
    ev_data = EventModel.objects.get(id = id)
    
    if req.method == 'POST':
        event_title = req.POST.get('event_title')
        event_type = req.POST.get('event_type')
        event_description = req.POST.get('event_description')
        event_date = req.POST.get('event_date')
        status = req.POST.get('status')
        location = req.POST.get('location')
        
        ev_data.event_title = event_title
        ev_data.event_type = event_type
        ev_data.event_description = event_description
        ev_data.event_date = event_date
        ev_data.status = status
        ev_data.location = location
        ev_data.save()
        
        return redirect('eventListPage')
    
    return render(req,'eventUpdate.html',{'ev_data':ev_data})




