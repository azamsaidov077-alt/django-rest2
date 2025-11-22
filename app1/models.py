from django.db import models
from django.utils.text import slugify

class Customer(models.Model):
    customer_id = models.AutoField(primary_key=True)
    company_name = models.CharField(max_length=100)
    contact_name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    slug = models.SlugField( unique=True,blank=True)
    def save(self,*args,**kwargs):
        if not self.slug:
            base_slug = slugify(self.company_name)
            slug=base_slug
            counter=1
            while Customer.objects.filter(slug=slug).exists():
                slug=f"{base_slug}-{counter}"
                counter+=1

            self.slug=slug
        super().save(*args,**kwargs)
    def __str__(self):
        return self.company_name



class Employee(models.Model):
    employee_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    def save(self,*args,**kwargs):
        if not self.slug:
            base_slug = slugify(self.first_name)
            slug=base_slug
            counter=1
            while Employee.objects.filter(slug=slug).exists():
                slug=f"{base_slug}-{counter}"
                counter+=1

            self.slug=slug
        super().save(*args,**kwargs)
    def __str__(self):
        return self.first_name



class Order(models.Model):
    customer_id = models.ForeignKey(Customer,on_delete=models.CASCADE,related_name="customer_orders")
    employee_id = models.ForeignKey(Employee,on_delete=models.CASCADE,related_name="employee_orders")
    product_name = models.CharField(max_length=100)
    order_id = models.AutoField(primary_key=True)
    order_date = models.DateField(null=True,blank=True)
    required_date = models.DateField(null=True,blank=True)
    shipped_date = models.DateField(null=True,blank=True)
    slug = models.SlugField(unique=True, blank=True)

    def save(self,*args,**kwargs):
        if not self.slug:
            base_slug = slugify(self.product_name)
            slug=base_slug
            counter=1
            while Order.objects.filter(slug=slug).exists():
                slug=f"{base_slug}-{counter}"
                counter+=1

            self.slug=slug
        super().save(*args,**kwargs)

    def __str__(self):
        return self.product_name
