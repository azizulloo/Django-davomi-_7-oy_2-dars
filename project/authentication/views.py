from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from .forms import LoginForm, RegistrationForm


def user_login(request):
    if request.method=="POST":
        form=LoginForm(data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request, user)
            messages.success(request, message="Authentication o'tdingiz !")
            return redirect('main')
            
    else:
        form=LoginForm()
        
    context={
        "form":form
    }
    return render(request, template_name="auth/login.html", context=context)



def user_register(request):
    if request.method=="POST":
        form=RegistrationForm(data=request.POST)
        if form.is_valid():
            user=form.save()
            messages.success(request, message="Registratsiyadan o'tdingiz !")
            return redirect("login")
    else:
        form=RegistrationForm()
    context={
        "form":form
    }
    return render(request, template_name="auth/register.html", context=context)



def user_logout(request):
    logout(request)
    return redirect("login")