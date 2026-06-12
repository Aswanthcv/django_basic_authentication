from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.models import User

# Create your views here.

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


  return render(request,'register.html')

def index(request):
    return render(request, 'index.html')

def profile(request):
    return render(request, 'profile.html')

def login(request):
    return render(request, 'login.html')
