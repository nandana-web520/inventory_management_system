from django.db import models

class category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    def __str__(self):
        return self.name

class product(models.Model):
    Category= models.ForeignKey(category,on_delete= models.CASCADE)
    Name=models.CharField(max_length=100)
    Price = models.DecimalField( max_digits=10 ,decimal_places=2)
    Stock = models.PositiveIntegerField()
    Description = models.TextField(blank=True)

    def __str__(self):
        return self.Name
