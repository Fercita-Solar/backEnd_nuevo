from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now

# Create your models here.
class Client(models.Model):
    name=models.CharField(max_length=50,verbose_name="Nombre")
    addres=models.CharField(max_length=100,verbose_name="Dirección")
    email=models.EmailField(max_length=50,verbose_name="Correo")

    class Meta:
        verbose_name="Cliente"
        verbose_name_plural="Clientes"

    def __str__(self):
        return self.name
    
class Category(models.Model):
    name=models.CharField(max_length=50,verbose_name="Nombre Categoria")

    class Meta:
        verbose_name="Categoria"
        verbose_name_plural="Categorias"

    def __str__(self):
        return self.name
    
    
class Ot(models.Model):
    name=models.CharField(max_length=50,verbose_name="Nombre Ot")
    detail=models.TextField(verbose_name="Detalle")
    dateOt=models.DateTimeField(default=now,verbose_name="Fecha Creación")
    owner=models.ForeignKey(User,on_delete=models.CASCADE,verbose_name="Responsable")
    ctg = models.ManyToManyField('Category',verbose_name="Categoria")
    clt = models.ForeignKey(Client,verbose_name="Asignada",on_delete=models.CASCADE)
    
    

    class Meta:
        verbose_name="Orden"
        verbose_name_plural="Ordenes"

    def __str__(self):
        return self.name
    




    


