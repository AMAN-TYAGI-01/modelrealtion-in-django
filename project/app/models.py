from django.db import models

# Create your models here.

# charfil()= max.length=255,blank=True,False ,null=True,False,verbose_name=isme name change kar sakte hai  input fild
# ka jese name:<input type='text'> isme browser par name ayega ab isko verbose_name=aman likhne se aman dikhega


# abstract model inheritance=isme comman content sabhi classo me aajata hai or jo pehli class me meta me abstract=True likh denge or jo content dusri class me nhi chaiye usko none likhege jese city=none
# abstract model me comman table database me show nhi hoti hai 
class Comman(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    city=models.CharField

    class Meta:
        abstract=True

class Student(Comman):
    branch=models.CharField(max_length=69)
    fees=models.IntegerField()
    city=None     #isme jese ki city nhi chaiye to city ko none kar diya    


class Faculty(Comman):
    salary=models.IntegerField()
    department=models.CharField(max_length=90)  

    class Meta:
        db_table="faculty"


# multi-table inheritance isme teeno table show hoti hai 

class A(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    city=models.CharField


class B(A):
    branch=models.CharField(max_length=69)
    fees=models.IntegerField()
    city=None     #isme jese ki city nhi chaiye to city ko none kar diya    


class C(A):
    salary=models.IntegerField()
    department=models.CharField(max_length=90)  

    class Meta:
        db_table="C"



# Proxy model inheritance=isme database me ek table show hogi lekin dono table work karengi 

class Real(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    city=models.CharField

class Proxy123(Real):
    class Meta:
        proxy=True   