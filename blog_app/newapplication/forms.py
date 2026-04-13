from calendar import c
# from dataclasses import fields
from dataclasses import fields
from pyexpat import model
from tkinter import Widget
from xml.dom.minidom import Attr
from django import forms
from django.forms import ModelForm
# from . models import student
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User



# class std_forms(forms.Form):
#     st_name=forms.CharField(required=True ,label='Name',widget=forms.TextInput(attrs={'class':"form-control"}))
#     st_fname=forms.CharField(required=True ,label='f/Name',widget=forms.TextInput(attrs={'class':"form-control"}))
#     st_phone=forms.CharField(required=True,label='Phone',widget=forms.TextInput(attrs={'class':"form-control"}))
#     St_des=forms.EmailField(required=True,label='Descriptions',widget=forms.TextInput(attrs={'class':"form-control"}))
#     
#   
# 
#   

# class std_forms(forms.ModelForm):
#     class Meta:
#         model=student
#         fields='__all__'
        



class singup(UserCreationForm):
    class Meta:
       model=User
       fields=['username','first_name','last_name','email','password1','password2']
       Widgets={
                          'username':forms.TextInput(attrs={"class":"form-control" }),
                'first_name':forms.TextInput(attrs={"class":"form-control" }),
                'last_name':forms.TextInput(attrs={"class":"form-control" }),
                'email':forms.EmailInput(attrs={"class":"form-control" }),
                'password1':forms.PasswordInput(attrs={"class":"form-control" }),
                'password2':forms.PasswordInput(attrs={"class":"form-control" }),
       }
         

    
      
      
  