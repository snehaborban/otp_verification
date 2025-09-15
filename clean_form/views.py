from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .forms import OtpForm, DataForm
import random, requests

def generate_otp():
    return str(random.randint(100000, 999999))


def home(request):
    if request.method == 'POST':
        form = DataForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data.get('name')
            email = form.cleaned_data.get('email')
            otp = generate_otp()
            
            request.session['otp'] = otp
          

            request.session['name'] = name
        
            
            send_mail(
                    subject = 'otp for verification',
                    message = f'your otp is {otp}',
                    from_email = 'connect@roshandamor.site' ,
                    recipient_list=[email],
                    fail_silently=False,
            )
           
            return redirect('enter_otp')
    else:
        form = DataForm()
    return render(request, 'clean_form/home.html', {'form': form})

def enter_otp(request):
    if request.method == 'POST':
        form = OtpForm(request.POST)
        if form.is_valid():
            user_otp = form.cleaned_data['otp']
            session_otp = request.session.get('otp')
            print("user otp: ", user_otp)
            print("session otp: ", session_otp)

            if str(user_otp) == str(session_otp):
                return redirect('thank_you')
            else:
                form.add_error(None, 'otp not match')
        else:
            print(form.errors)    
    else:
        form = OtpForm()
    return render(request, 'clean_form/enter_otp.html', {'form': form})

def thank_you(request):
    name = request.session.get('name', 'User')
    return render(request, 'clean_form/thank_you.html')

