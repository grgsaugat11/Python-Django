from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Book
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url = '/login/')
def book(request):
    # return HttpResponse("Yokosoo.... Welcome To My Domainn!!")
    if request.method == 'POST':
        bn = request.POST.get("book_name")
        bd = request.POST.get("book_description")
        bi = request.FILES.get("book_image")
        Book.objects.create(book_name = bn, book_description = bd, book_image = bi)
        return redirect('/')
    queryset = Book.objects.all()
    context = {'books': queryset}
    return render(request,"pustak/books.html",context)

@login_required(login_url = '/login/')
def delete_book(request, id):
    data = Book.objects.get(id=id)
    data.delete()
    return redirect('/')

@login_required(login_url = '/login/')
def update_book(request, id):
    queryset = Book.objects.get(id=id)
    if request.method == "POST":
        bn = request.POST.get('book_name')
        bd = request.POST.get('book_description')
        bi = request.FILES.get('book_image')

        queryset.book_name = bn
        queryset.book_description = bd  
        if bi:
            queryset.book_image = bi
        queryset.save()
        return redirect('/')
    context = {'book':queryset}
    return render(request, 'pustak/updatebooks.html',context)

def login_page(request):
    if request.method == 'POST':
        un = request.POST.get('username')
        pw = request.POST.get('password')
        user = authenticate(username = un, password = pw)
        if user is None:
            messages.error(request,"Invalid Credentials")
            return redirect('/login/')
        else:
            login(request,user)
            return redirect('/')
    
    return render(request, 'pustak/login.html')

from django.core.mail import send_mail
from django.conf import settings

def register_page(request):
    if request.method == 'POST':
        fn = request.POST.get('first_name')
        ln = request.POST.get('last_name')
        un = request.POST.get('username')
        pw = request.POST.get('password')
        em = request.POST.get("email")
        if not fn or not ln or not un or not pw or not em:
            messages.error(request,"All fields are required")
            return redirect('/register/')
        if User.objects.filter(username = un).exists():
            messages.error(request,"User already exists")
            return redirect('/register/')
        User.objects.create_user(first_name = fn, last_name = ln, username = un, password = pw, email = em)
        try:
            subject = 'Welcome to BMS'
            message = f'Hello {fn} {ln} \n\n Thank You For Registering \n Your  username is {un}'
            email_from = settings.EMAIL_HOST_USER
            recipent_list = [em,]
            send_mail(subject,message,email_from,recipent_list)
        except:
            pass
        messages.success(request,"Registration Successful!!")
        return redirect('/login/')

    return render(request, 'pustak/register.html')

@login_required(login_url = '/login/')
def logout_page(request):
    if request.method == 'POST':
        logout(request)
        return redirect('/login/')