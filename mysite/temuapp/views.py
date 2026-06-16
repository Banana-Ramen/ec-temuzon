from django.http import Http404
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views.generic import View, TemplateView
from temuapp.models import Account_user,Shopping_category,Shopping_item,Shopping_itemsincart,Shopping_purchase,Shopping_purchasedetail,Administrator_admin
from temuapp.forms import AccountLoginForm,AccountCreateForm


def index(request):
    return render(request, "main.html")


class AccountLogin(View):

    def get(self, request):
        form = AccountLoginForm()
        context = {
            "form": form,
        }
        return render(request, "login.html", context)

    def post(self, request):
        form = AccountLoginForm(request.POST)
        loginuser = Account_user()
        loginuser.user_id = form.post("user_id")
        loginuser.password = form.post("password")
        for user in Account_user:
            if user.user_id == loginuser.user_id and user.password == loginuser.password:
                return render(request, "main.html", {"user": user})

        return render(request, "login.html", {"error": "ログイン失敗"})

    
class AccountCreate(View):

    def get(self, request):
        form = AccountCreateForm()
        context = {
            "form": form,
        }
        return render(request, "registerUser.html", context)

    def post(self, request):
        form = AccountCreateForm(request.POST)
        registeruser = Account_user()
        registeruser.user_id = request.POST.get("user_id")
        registeruser.password = request.POST.get("password")
        registeruser.name = request.POST.get("name")
        registeruser.address = request.POST.get("address")
        context={
            "user_id":registeruser.user_id,
            "password":registeruser.password,
            "name":registeruser.name,
            "address":registeruser.address,
        }
        return render(request,"registerUserConfirm.html",context)
    

class AccountCreateConfirm(View):

    def get(self, request):
        form = AccountCreateForm()
        context = {
            "form": form,
        }
        return render(request, "registerUser.html", context)

    def post(self, request):
        form = AccountCreateForm(request.POST)
        registeruser = Account_user()
        registeruser.user_id = request.POST.get("user_id")
        registeruser.password = request.POST.get("password")
        registeruser.name = request.POST.get("name")
        registeruser.address = request.POST.get("address")
        registeruser.save()
        context={
            "name":registeruser.name,
        }
        return render(request,"registerUserCommit.html",context)


class Search