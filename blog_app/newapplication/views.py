
from multiprocessing import context
from xhtml2pdf import pisa
from os import name
import re
from sys import stderr
from tkinter import NO
from unicodedata import category
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from requests import get, post
# from . forms import std_forms,singup
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.template.loader import get_template
from django.http import HttpResponse
from xhtml2pdf import pisa

def render_to_pdf(template_src, context_dict={}):
    template = get_template(template_src)
    html  = template.render(context_dict)
    response = HttpResponse(content_type='application/pdf')
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF', status=400)
    return response

def generate_pdf(request):
    ph=Photo.objects.all()
    context = {'name': ph, 'course': 'Django Development'}
    return render_to_pdf('pdf_template.html', context)


def homepage(request):
    
    

# login page @login_required(login_url='login')
# def login_page(request):
#     if request.method=="POST":
#         username=request.POST.get("name")
#         password=request.POST.get("password")
#         valid_dat=authenticate(request, username=username,password=password)
#         if valid_dat is not None:
#             login(request,valid_dat)
#             return redirect('gallry')
#         else:
#             return HttpResponse("increcct password enter ")
#     return render(request,'login.html')

# 

# singup page 
# def signup_page(request):
#     if request.method == "POST" :
#         username=request.POST.get("name")
#         password=request.POST.get("password")
#         # users=User.objects.create_user(username=username,password=password)
#         if User.objects.filter(username=username).exists():
#             return HttpResponse('This is  already Existed')
#         users=User.objects.create_superuser(username=username,password=password)
    
#         users.save()
#         return redirect('login')
       
    # else:
    #     return HttpResponse('Please try again')

    # if request.method=="POST":
    #     sing=singup(request.POST)
    #     if sing.is_valid():
    #         sing.save()
    #         return redirect('login')
    #     else:
    #        return HttpResponse("not login")


    # sing_up=UserCreationForm()
    # if request.method=="POST":
    #     sing_up=UserCreationForm(request.POST)
    #     if sing_up.is_valid():
    #         sing_up.save()
    #         # return HttpResponse("fom submited successfuly")
    #         return redirect('login')
    #     else:
    #         HttpResponse("not login")

    # return render(request,'sign_up.html')

# logout page 
    
def log_out(request):
    logout(request)
    return redirect('login')