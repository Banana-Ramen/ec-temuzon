from django.db import models

# Create your models here.
class Account_user(models.Model):

    class Meta:

        db_table="account_user"

    
    user_id=models.CharField(verbose_name="会員ID",max_length=128,primary_key=True)
    password=models.CharField(verbose_name="パスワード",max_length=256)
    name=models.CharField(verbose_name="名前",max_length=128)
    address=models.CharField(verbose_name="住所",max_length=256)


class Shopping_category(models.Model):

    class Meta:

        db_table="shopping_category"

    
    category_id=models.IntegerField(verbose_name="カテゴリID",primary_key=True)
    name=models.CharField(verbose_name="カテゴリ名",max_length=256)


class Shopping_item(models.Model):

    class Meta:

        db_table="shopping_item"

    
    item_id=models.IntegerField(verbose_name="商品ID",primary_key=True)
    name=models.CharField(verbose_name="商品名",max_length=128)
    manufacturer=models.CharField(verbose_name="メーカー名",max_length=32)
    color=models.CharField(verbose_name="商品の色",max_length=16)
    price=models.IntegerField(verbose_name="価格")
    stock=models.IntegerField(verbose_name="在庫数")
    recommended=models.BooleanField(verbose_name="オススメ",default=0)
    category=models.ForeignKey(Shopping_category,verbose_name="カテゴリID",on_delete=models.CASCADE)


class Shopping_itemsincart(models.Model):

    class Meta:

        db_table="shopping_itemsincart"

    
    amount=models.IntegerField(verbose_name="数量")
    booked_date=models.DateTimeField(verbose_name="登録日",auto_now_add=True)
    item=models.ForeignKey(Shopping_item,verbose_name="商品ID",on_delete=models.CASCADE)
    user=models.ForeignKey(Account_user,verbose_name="会員ID",max_length=128,on_delete=models.CASCADE)
    

class Shopping_purchase(models.Model):

    class Meta:

        db_table="shopping_purchase"


    purchase_id=models.IntegerField(verbose_name="注文ID",primary_key=True)
    destination=models.CharField(verbose_name="配送先",max_length=256)
    booked_date=models.DateTimeField(verbose_name="注文日",auto_now_add=True)
    cancel=models.BooleanField(verbose_name="キャンセル")
    user=models.ForeignKey(Account_user,verbose_name="注文者",max_length=128,on_delete=models.CASCADE)


class Shopping_purchasedetail(models.Model):

    class Meta:

        db_table="shopping_purchasedetail"


    purchase_detail_id=models.IntegerField(verbose_name="注文詳細ID",primary_key=True)
    amount=models.IntegerField(verbose_name="注文数")
    item=models.ForeignKey(Shopping_item,verbose_name="商品ID",on_delete=models.CASCADE)
    purchase=models.ForeignKey(Shopping_purchase,verbose_name="注文ID",on_delete=models.CASCADE)


class Administrator_admin(models.Model):

    class Meta:

        db_table="administrator_admin"

    
    admin_id=models.CharField(verbose_name="管理者ID",max_length=128,primary_key=True)
    password=models.CharField(verbose_name="パスワード",max_length=256)


class CategoryForm(models.Model):
    category_id=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=256)
    def __str__(self):
        return self.name

