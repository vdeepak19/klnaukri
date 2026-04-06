from re import S

from django.shortcuts import render, redirect

# Create your views here.
def adminapphomepage(request):
    return render(request,'adminapp/projecthomepage.html')

def printer(request):
    user_input = ""
    if request.method == "POST":
        user_input = request.POST['klu']
    a1= {'klu':user_input}
    return render(request,'adminapp/printer.html', a1)

def timetable(request):
    return  render(request,'adminapp/timetable.html')

from fastapi.background import P
import pytz
import datetime
def time1(request):
    a2 = None
    if request.method == 'POST':
        klu = request.POST.get('klu')
        time1 = pytz.timezone(klu)
        print("Current Time is : ", datetime.datetime.now(time1))
        current_time = datetime.datetime.now(time1)
        a2 = f"Current Time is: {current_time}"
    return render(request, 'adminapp/time1.html', {'a2': a2})

from django.shortcuts import render, redirect
from .forms import UserForm1
from django.contrib.auth.hashers import make_password

def signup(request):
    if request.method == 'POST':
        form = UserForm1(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.password = make_password(form.cleaned_data['password'])
            user.save()
            return redirect('adminapphomepage')
    else:
        form = UserForm1()

    return render(request, 'adminapp/signup.html', {'form': form})

import requests
def weather1(request):
    weather_data = {}
    error_message = ""
    if request.method == "POST":
        city = request.POST.get('city')
        api_key = "ca59749fbbf6306df9d2cf54044a0d4b"
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url).json()
        if "main" in response:
            weather_data = {
                "city": city,
                "temperature": response["main"]["temp"],
                "description": response["weather"][0]["description"],
                "humidity": response["main"]["humidity"]
            }
        else:
            error_message = "Wrong Input / No City Found"
    return render(request, "adminapp/weather.html", {
        "weather": weather_data,
        "error": error_message
    })
#-----------------------------------------------------------    
from django.contrib.auth.hashers import check_password
from django.shortcuts import render, redirect
from .models import Useraccount

def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = Useraccount.objects.get(email=email)
            if check_password(password, user.password):
                print(password)
                request.session['user_email'] = user.email
                request.session['user_name'] = user.firstname
                return redirect('adminapphomepage')
            else:
                error = "Invalid Password"
        except Useraccount.DoesNotExist:
            error = "User not found"
        return render(request, 'adminapp/login.html', {'error': error})
    return render(request, 'adminapp/login.html')
def logout(request):
    request.session.flush()
    return redirect('login')

#-----------------------------------------
from .forms import *
from django.core.mail import send_mail
def feedback_view(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save()
            send_mail(
                subject="Feedback Submitted Successfully",
                message=(
                    f"Dear {feedback.student_name},\n\n"
                    "Thank you for submitting feedback "
                    "for your course at KL University.\n\n"
                    "Your response has been recorded successfully. - This is just a sample from PFSD Class on 23.3.26"
                ),
                from_email='amdeepakv@gmail.com',
                recipient_list=[feedback.student_email],
                fail_silently=False
            )
            return render(request,"adminapp/success.html")
    else:
        form = FeedbackForm()
    return render(request,"adminapp/feedback_form.html",{"form": form})