from django.shortcuts import render, redirect
from .models import Student
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# 🔐 LOGIN REQUIRED HOME
@login_required(login_url='login')
def home(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        Student.objects.create(name=name, age=age)
        return redirect('/')

    data = Student.objects.all()
    return render(request, 'home.html', {'data': data})


def edit(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.save()
        return redirect('home')

    return render(request, 'edit.html', {'student': student})


def delete(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('home')


# 🔐 LOGIN
def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid Credentials'})

    return render(request, 'login.html')


# 🚪 LOGOUT
def user_logout(request):
    logout(request)
    return redirect('login')