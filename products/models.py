from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from taggit.managers import TaggableManager
from django.utils import timezone
from django.contrib.auth.models import User



FLAG_TYPE=[
    ('New','New'),
    ('Sale','Sale'),
    ('Feature','Feature'),
]
class Product(models.Model):
    name=models.CharField(_('name'),max_length=120)
    flag=models.CharField(_('flag'),choices=FLAG_TYPE)
    price=models.FloatField(_('price'))
    image=models.ImageField(_('image'),upload_to='photo_product')    # _('image')  خاص بالترجمة
    brand=models.ForeignKey('Brand',verbose_name=_('brand'),related_name='product_brand',on_delete=models.SET_NULL,null=True,blank=True)     
    tags = TaggableManager()
    subtitle=models.TextField(_('subtitle'),max_length=500)
    descriptions=models.TextField(_('descriptions'),max_length=50000)
    slug=models.SlugField(null=True,blank=True)
    sku=models.IntegerField(_('sku'))
    quantity=models.FloatField(_('quantity'))
    
    
    def save(self,*args,**kwargs):
        self.slug=slugify(self.name)
        super().save(*args,**kwargs)
    
    
    def __str__(self):
        return self.name

class Brand(models.Model):
    name=models.CharField(_('name'),max_length=120)
    image=models.ImageField(_('image'),upload_to='photo_brand')
    slug=models.CharField(null=True,blank=True)
    
    def save(self, *args, **kwargs):
        self.slug=self.slug(self.name)
       
        super(Brand, self).save(*args, **kwargs) # Call the real save() method
    
    def __str__(self):
        return self.name

class ProductImage(models.Model):
    product=models.ForeignKey(Product,related_name='images_product',on_delete=models.CASCADE)
    image=models.ImageField(upload_to='images_product')
    

class Review(models.Model):
    user=models.ForeignKey(User,related_name='review_user',on_delete=models.SET_NULL,null=True,blank=True)
    product=models.ForeignKey(Product,related_name='review_product',on_delete=models.CASCADE)
    review=models.TextField(max_length=500)
    rate=models.IntegerField(choices=[(i,i) for i in range(1,6)])
    publish_date=models.DateTimeField(default=timezone.now)
    
    
    def __str__(self):
        return f'{self.user}---{self.rate}'
    

