from django.db import models

class e_commerceModel(models.Model):
    product_id = models.AutoField(primary_key = True)
    product_name = models.CharField(max_length=255)
    category_name= models.CharField(max_length=255)
    category_id= models.IntegerField()
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    image_url= models.CharField(max_length=255)
    


    class Meta:
        db_table="products_tbl"

class loginModel(models.Model):
    id = models.AutoField(primary_key = True)
    email = models.CharField(max_length=255)
    password = models.CharField(max_length=255)
    surname = models.CharField(max_length=255)

    class Meta:
        db_table="login_tbl"

class electronicsModel(models.Model):
    product_id = models.AutoField(primary_key = True)
    product_name = models.CharField(max_length=255)
    Description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    image_url= models.CharField(max_length=255)


    class Meta:
        db_table="Electronics_tbl"

class kitchenappliancesModel(models.Model):
    product_id = models.AutoField(primary_key = True)
    product_name = models.CharField(max_length=255)
    Description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    image_url= models.CharField(max_length=255)


    class Meta:
        db_table="kitchen_Appliances_tbl"


class clothingModel(models.Model):
    product_id = models.AutoField(primary_key = True)
    product_name = models.CharField(max_length=255)
    Description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    image_url= models.CharField(max_length=255)


    class Meta:
        db_table="clothing_accessories_tbl"


class groceriesModel(models.Model):
    product_id = models.AutoField(primary_key = True)
    product_name = models.CharField(max_length=255)
    Description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    image_url= models.CharField(max_length=255)


    class Meta:
        db_table="foodstuffs_tbl"


class orderModel(models.Model):
    order_id = models.AutoField(primary_key = True)
    product_name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)


    class Meta:
        db_table="orders_tbl"





# Create your models here.
