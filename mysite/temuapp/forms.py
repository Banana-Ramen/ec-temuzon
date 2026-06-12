from django import forms
from temuapp.models import Category


class AccountLoginForm(forms.Form):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.label_suffix = ""


    id = forms.CharField(label="会員ID", max_length=128)
    password = forms.CharField(label="パスワード", max_length=256)


class AccountCreateForm(forms.Form):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.label_suffix = ""


    id = forms.CharField(label="会員ID", max_length=128)
    password = forms.CharField(label="パスワード",max_length=256)
    passwordcheck = forms.CharField(label="パスワード（確認）",max_length=256)
    name = forms.CharField(label="お名前", max_length=128)
    location = forms.CharField(label="ご住所", max_length=256)


class CategoryForm(forms.Form):
    category = forms.ModelChoiceField(
        queryset=Category.objects.order_by('category_id'),
        label='カテゴリ',
        to_field_name='category_id',
        empty_label='すべて'
    )