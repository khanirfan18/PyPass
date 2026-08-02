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
     selected_length = int(request.POST.get("length","12"))

     if pass_gen == "on" or selected_length == 12:
          password = ''.join(secrets.choice(
          string.ascii_letters + string.digits + "!@#$%^&*"
          ) for _ in range(selected_length))
          result = password
          params = {'operation':'Generate Random Pass', 'result': result,'gen_feat': pass_gen}
          return render(request,'analyze.html',params)

     
     return render(request, "analyze.html", {
          "operation": "No Action",
          "result": "Please select an option."
     })


          
