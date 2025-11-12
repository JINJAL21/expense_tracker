from django.shortcuts import render,redirect

# Create your views here.      
#24/10/25
from django.views.generic import View,UpdateView
from expense_app.forms import ExpenseForm
from expense_app.models import Expense
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.db.models import Q


# Add Expense View
class Add_expense_view(View):

    def get(self,request):

        form = ExpenseForm()

        return render(request,"expense_add.html",{"form":form})

    def post(self,request):

        print(request.POST)

        form = ExpenseForm(request.POST)

        if form.is_valid():

            print(form.cleaned_data)

            expense = form.save(commit=False)  # lets you attach the login user before saving

            expense.user = request.user  # link expense to the logged in user

            expense.save()

            return redirect("home")

        return render(request,"expense_add.html",{"form":form})


# Expenselist View

class ExpenseListView(View):

    def get(self,request):

        expenses = Expense.objects.filter(user=request.user) # only list the expense of logged in user

        return render(request,"expense_list.html",{"expenses":expenses})


# Update View

class ExpenseUpdateView(UpdateView):

    model = Expense

    form_class = ExpenseForm

    template_name = "expense_update.html"

    success_url = reverse_lazy("home")  # used for redirecting

    def get_queryset(self):   # now logged in user can update their own data only

        return Expense.objects.filter(user = self.request.user)


# class ExpenseUpdateView(View):       this method is long, we need to call get and post

#     def get(self,request,**kwargs):

#         id = kwargs.get("pk")

#         expense = Expense.objects.get(user=request.user,id=id)  

#         form = ExpenseForm(instance=expense)        used to show existing data in form

#         return render(request,"expense_update.html",{"form":form})

        

# Delete View

class ExpenseDeleteView(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        expense = get_object_or_404(Expense, id=id , user=request.user)

        expense.delete()

        return redirect("home")


# Search View

class ExpenseSearchView(View):

    template_name = "expense_search.html"

    def get(self,request):

        # getting query from url

        query = request.GET.get("q")

        # filtering all expenses of logged in user

        expenses = Expense.objects.filter(user = request.user)

        # filtering using the given query from the above filtered expenses

        if query:

            expenses = expenses.filter(Q(title__icontains = query) | Q(category__icontains = query))  # import Q filter

        return render(request,self.template_name,{"expenses":expenses})