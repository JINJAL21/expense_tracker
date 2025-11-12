"""
URL configuration for expense_tracker project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from user_app.views import RegisterView,LoginView,LogoutView,BaseView
from expense_app.views import Add_expense_view,ExpenseListView,ExpenseUpdateView,ExpenseDeleteView,ExpenseSearchView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/',RegisterView.as_view(),name="signup"),
    path('signin/',LoginView.as_view(),name="login"),
    path('signout/',LogoutView.as_view(),name="logout"),
    path('add_expense/',Add_expense_view.as_view(),name="expense_add"),
    path('list_expense/',ExpenseListView.as_view(),name="expense_list"),
    path('update_expense/<int:pk>',ExpenseUpdateView.as_view(),name="update"),
    path("",BaseView.as_view(),name="home"),
    path('delete/<int:pk>',ExpenseDeleteView.as_view(),name="expense_delete"),
    path('search/',ExpenseSearchView.as_view(),name="expense_search")
]
