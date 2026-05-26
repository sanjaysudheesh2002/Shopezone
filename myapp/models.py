from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import User


class user_table(models.Model):
    name = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='photos/')
    email = models.EmailField(max_length=100)
    phone = models.CharField(max_length=15)
    gender = models.CharField(max_length=100)
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)


class Staf_table(models.Model):
    name = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    post = models.IntegerField()
    photo = models.ImageField(upload_to='')
    email = models.EmailField(max_length=100)
    phone = models.CharField(max_length=15)
    gender = models.CharField(max_length=100)
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)



class product_table(models.Model):
    image = models.ImageField(upload_to='')
    p_name = models.CharField(max_length=100)
    price = models.CharField(max_length=1000)
    quantity = models.IntegerField()
    p_details = models.CharField(max_length=10000)
    product_id= models.CharField(max_length=20, unique=True)

class complaint_table(models.Model):
    complaint = models.CharField(max_length=100)
    date = models.DateField(auto_now_add=True)
    reply = models.CharField(max_length=100,null=True,blank=True)
    uid = models.ForeignKey(user_table, on_delete=models.CASCADE)
    product=models.ForeignKey(product_table,on_delete=models.CASCADE,null=True,blank=True)


class review_table(models.Model):
    uid = models.ForeignKey(user_table, on_delete=models.CASCADE)
    Product_id = models.ForeignKey(product_table, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    review = models.CharField(max_length=10000)
    rating = models.IntegerField()


class order_table(models.Model):
    uid = models.ForeignKey(user_table, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=100, default="pending")
    amount = models.IntegerField()


class ordetails_table(models.Model):
    order = models.ForeignKey(order_table, on_delete=models.CASCADE)
    product = models.ForeignKey(product_table, on_delete=models.CASCADE)
    quantity = models.IntegerField()


class assign_table(models.Model):
    sid = models.ForeignKey(Staf_table, on_delete=models.CASCADE)
    order_detail = models.ForeignKey(ordetails_table, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=1000, default="pending")