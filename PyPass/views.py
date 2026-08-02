from django.http import HttpResponse
from django.shortcuts import render
import secrets
import string

def index(request):
     return render(request,'index.html')

result = ""
operation = []

def analyze(request):
     user_input = request.POST.get("pass_text", "")

     pass_gen = request.POST.get("random-gen","off")
     strength_check = request.POST.get("strength-check","off")


     if pass_gen == "on":
          password = ''.join(secrets.choice(
          string.ascii_letters + string.digits + "!@#$%^&*"
          ) for _ in range(10))
          result = password
          params = {'operation':'Generate Random Pass', 'result': result}
          return render(request,'analyze.html',params)
     else:
          return HttpResponse('error')
          
