from django.shortcuts import render
from django.contrib import messages
from django.shortcuts import redirect
from .models import UserData
# Create your views here.

def home(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        
        #validation
        if not name or not email or not age:
            messages.error(request, "All fields are required")
            return redirect('home')
        
        if not age.isdigit():
            messages.error(request, "Age must be a number")
            return redirect('home')
        
        if int(age) < 18:
            messages.warning(request, "You must atleast 18")
            return redirect('home')
        
        #Save to DataBase
        UserData.objects.create(name=name, email=email, age=age)
        
        #success
        messages.success(request, "Form submitted successfullly")
    return render(request, 'home.html')