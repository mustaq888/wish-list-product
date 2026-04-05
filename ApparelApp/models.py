from django.db import models


class Register(models.Model):
    username = models.CharField(max_length=100, primary_key=True)
    password = models.CharField(max_length=100)
    contact = models.CharField(max_length=20)
    email = models.EmailField(max_length=254)
    address = models.TextField()

    class Meta:
        db_table = "register"


class AddProduct(models.Model):
    productid = models.AutoField(primary_key=True)
    productname = models.CharField(max_length=255)
    product_type = models.CharField(max_length=100)
    product_style = models.CharField(max_length=100)
    product_brand = models.CharField(max_length=100)
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.CharField(max_length=255)

    class Meta:
        db_table = "addproduct"


class Feedback(models.Model):
    username = models.CharField(max_length=100)
    feedback = models.TextField()
    feedback_date = models.DateTimeField()

    class Meta:
        db_table = "feedback"


class CustomerOrder(models.Model):
    purchaser_name = models.CharField(max_length=100)
    product_id = models.TextField()
    purchase_date = models.DateTimeField()
    purchaser_details = models.TextField()
    product_details = models.TextField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    card_no = models.CharField(max_length=32)
    cvv_no = models.CharField(max_length=4)

    class Meta:
        db_table = "customer_order"
