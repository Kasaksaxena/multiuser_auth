from django.shortcuts import render,redirect
from .forms import SignupForm
from django.contrib.auth import authenticate,login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
# Create your views here.
def home(request):
    return render(request,'home.html')
def signup_view(request):
    if request.method=="POST":
        form=SignupForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,"Registration Successful! Please log in")
            return redirect('login')
        else:
            messages.error(request,"Please correct the errors")
    else:
            form=SignupForm()
    return render(request,'signup.html',{'form':form})
def login_view(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            if user.role=="patient":
                return redirect('patient_dashboard')
            elif user.role=='doctor':
                return redirect('doctor_dashboard')
            else:
                return render(request,'login.html',{'error':'Invalid username or password'})
    return render(request,'login.html')

@login_required
def patient_dashboard(request):
    return render(request,'patient_dashboard.html',{'user':request.user})   

@login_required
def doctor_dashboard(request):
    return render(request,'doctor_dashboard.html',{'user':request.user})   