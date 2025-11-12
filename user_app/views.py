from django.shortcuts import render , redirect
from django.views.generic import View
from user_app.forms import UserregistrationForm
from user_app.models import User
from django.contrib.auth import authenticate,login,logout
from expense_app.models import Expense

# Create your views here.

# Registrations view
# methods required : get , post

class RegisterView(View):

    def get(self,request):

        form = UserregistrationForm()

        return render(request,"signup.html",{"form":form})

    def post(self,request):

        print(request.POST)

        username = request.POST.get('username')

        first_name = request.POST.get('first_name')

        last_name = request.POST.get('last_name')

        password = request.POST.get('password')

        email = request.POST.get('email')

        User.objects.create_user(username=username,first_name=first_name,last_name=last_name,password=password,email=email)

        form = UserregistrationForm()

        return redirect("login")

# Login View
# methods required : get,post

class LoginView(View):

    def get(self,request):

        return render(request,"signin.html")

    def post(self,request):

        username = request.POST.get('username')

        password = request.POST.get('password')

        # Authenticating user data >> authenticate()             import authenticate
        # login user >> login()    

        user = authenticate(request,username=username,password=password)

        if user:

            login(request,user)   #import login

            return redirect("home")

        return render(request,"signin.html")


# Logout View
# method required : get

class LogoutView(View):

    def get(self,request):

        logout(request)

        return redirect("home")

    
# Home page view

class BaseView(View):

    def get(self,request):

        if request.user.is_authenticated:

             expenses = Expense.objects.filter(user = request.user) # to list expenses of logged in user in home

             total_expense = sum(i.amount for i in expenses)

             return render(request,"home.html",{"expenses":expenses,"total_expense":total_expense,})

        return render(request,"home.html")
