from django.urls import path
from . import views

app_name="temuapp"

urlpatterns=[
    path('',views.index),
    path('accountLogin/',views.AccountLogin.as_view(),name="account_login"),
    path('accountCreate/',views.AccountCreate.as_view(),name="account_create"),
    path('accountCreateConfirm/',views.AccountCreateConfirm.as_view(),name="account_create_confirm"),
]