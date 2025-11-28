from django.shortcuts import render, redirect
from .models import *
from django.contrib import messages
from datetime import datetime
from django.core.mail import send_mail,EmailMessage
from django.template.loader import render_to_string
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
import re
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm


# Create your views here.
def index(request):
    category=Category.objects.all()

    cateid=request.GET.get("category")
    if cateid:
        momo=Momo.objects.filter(category=cateid)
    else:
        momo=Momo.objects.all()

    testimonial = Testimonials.objects.all()

    if request.method == "POST":
        data=request.POST
        name=data['name']
        email=data['email']
        phone = data['phone']
        message=data['message']
       

        contact_message =ContactMessage(name=name,email=email,phone = phone, message=message)
        contact_message.full_clean()
        contact_message.save()

        subject="Momo review"
        message=render_to_string('core/msg.html',{
                'name':name,
                'date':datetime.now()                                         
            })
        from_email='kamalbantawarai2002@gmail.com'
        recipient_list=[email,'kamalbantawarai2002@gmail.com']

        send_mail(subject,message,from_email,recipient_list,fail_silently=False)
        

        messages.success(request,f"Hi {name},Your Form is Submitted Successfully. Please check your email. !!!")
        return redirect('index')


       
    context={
        'category':category,
        'momo':momo,
        'testimonial': testimonial,
      
    }

    return render(request,'core/index.html',context)

@login_required(login_url='log_in')
def about(request):
    return render(request,'core/about.html')

@login_required(login_url='log_in')
def contact(request):
    return render(request,'core/contact.html')

@login_required(login_url='log_in')
def menu(request):
    return render(request,'core/menu.html')
@login_required(login_url='log_in')
def services(request):
    return render(request,'core/services.html')



def privacy(request):
    return render(request,'core/privacy.html')

def terms(request):
    return render(request,'core/terms.html')

def support(request):
    return render(request,'core/support.html')


'''

Authemtication part

'''

def register(request):
    if request.method=='POST':
        fname=request.POST['first_name']
        lname=request.POST['last_name']
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']
        password1=request.POST['password1']

        if password1 == password:

            error=[]

            if User.objects.filter(username=username).exists():
                error.append('username already exits!')
            
            if User.objects.filter(email=email).exists():
                error.append('email already exits!')
            
            if not re.search(r"[A-Z]",password):
                error.append('Passwrod must contain at least one upper case.')
            # if not re.search(r"^(?=.*?[A-Z])(?=.*?[a-z])(?=.*?[0-9])(?=.*?[#?!@$%^&*-]).{8,}$",password):
            #     error.append('Password must include uppercase, lowercase, number, special character, and be at least 8 characters long.')

            if not re.search(r"\d",password):
                error.append('Passwrod must contain at least one digit.')

            if not re.search(r"(?=.*?[#?!@$%^&*-])",password):
                error.append('Passwrod must contain at least one Special Character.')

            try:
                validate_password(password)

                if not error:
                    User.objects.create_user(first_name=fname,last_name=lname,username=username,email=email,password=password)
                    messages.success(request,'your account is successfully registered.')
                    return redirect('log_in')
                else:
                    for i in error:
                        messages.error(request,i)
                        return redirect('register')
            except ValidationError as e:
                for i in e.messages:
                    messages.error(request,i)
                return redirect('register')
            
        else:
            messages.error(request,'password and confirm password did not match')
            return redirect('register')

    return render(request,'accounts/register.html')

def log_in(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']
        remember_me=request.POST.get('remember_me') #on or None

        if not User.objects.filter(username=username).exists():
            messages.error(request,'username is not registered !!!')
            return redirect('log_in')
        
        user=authenticate(username=username,password=password) #none vaneko na mileko(na vaako)

        if user is not None: #not none vaneko data milyo (xa vaney)
            login(request,user)
            if remember_me:
                request.session.set_expiry(120000000)
            else:
                request.session.set_expiry(0)

            next=request.POST.get('next','') #/about/, /menu/ ....

            return redirect(next if next else 'index')
        
        else: #na huda yo error message aauxa
            messages.error(request,'password incorrect')
            return redirect('log_in')
        
    next=request.GET.get('next','') #/about/, /menu/ ....
    return render(request,'accounts/login.html',{'next':next})

def log_out(request):
    logout(request)
    return redirect('log_in')

@login_required(login_url='log_in')
def change_password(request):
    form=PasswordChangeForm(user=request.user) #current user password
    if request.method=='POST':
        form=PasswordChangeForm(user=request.user,data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('log_in')
    return render(request,'accounts/password_change.html',{'form':form})