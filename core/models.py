from django.db import models
# from phonenumber_field.modelfields import PhoneNumberField

# Create your models here.
class Category(models.Model):
    title=models.CharField(max_length=200) #veg,buf,chicken

    def __str__(self):
        return self.title

class Momo(models.Model):
    name=models.CharField(max_length=200) #veg steam momo
    category=models.ForeignKey(Category, on_delete=models.CASCADE) #veg
    price=models.DecimalField(max_digits=8,decimal_places=2)
    image=models.ImageField(upload_to="images")
  
    def __str__(self):
        return self.name
    
class Testimonials(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="testimonials")
    message = models.TextField()

    def __str__(self):
        return self.name
    
class ContactMessage(models.Model):
    name=models.CharField(max_length=200)
    email=models.EmailField()
    # phone=PhoneNumberField(region='NP')
    phone=models.CharField(max_length=20)
    message=models.TextField()

    def __str__(self):
        return self.name
                          

