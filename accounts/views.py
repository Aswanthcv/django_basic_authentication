from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login

# Create your views here.
def home(request):
    return render(request, 'home.html')

def register(request):

  #getting playload
  if request.method == 'POST':
      username = request.POST.get('username')
      email = request.POST.get('email')
      password = request.POST.get('pass')
      confirm_password = request.POST.get('cpass')

      #checking credentials

      if password != confirm_password:
          messages.error(request,'password do not match !')

      if User.objects.filter(username=username).exists():
          messages.error(request,'username already exists !')

      if User.objects.filter(email=email).exists():
          messages.error(request,'Email already exist !')  

      #saving data to database  
      user = User.objects.create_user(
          username=username,
          email=email,
          password=password
      )          
      user.save()

      messages.success(request,'you are successfully registered your account')
      return redirect('login')


  return render(request,'register.html')

def login_view(request):
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('pass')

        user = authenticate(request,username=username,password=password) 

        if user is not None:
            login(request,user)
            messages.success(request,'welcome back' )
            return redirect('home')
        else:
            messages.error(request,'Invalid credentials')
            return redirect('login')
        
    return render(request, 'login.html')

def index(request):
    return render(request, 'index.html')

def profile(request):
    return render(request, 'profile.html')
