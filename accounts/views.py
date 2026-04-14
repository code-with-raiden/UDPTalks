from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.http import HttpResponse
from .forms import CustomUserCreationForm

def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
        else:
            return HttpResponse("Signup failed: Invalid data")
    else:
        form = CustomUserCreationForm()

    return render(request, 'signup.html', {'form': form})



def log_in(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)   
            # return redirect('/home')   
        else:
            return HttpResponse("Login failed: Invalid credentials")
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})



def log_out(request):
    logout(request)
    return redirect("login")