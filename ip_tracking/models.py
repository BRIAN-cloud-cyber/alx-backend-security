from django.db import models #importing models module from django db package    

class RequestLog(models.Model): # creates a table named RequestLog in the database  
    ip_address = models.GenericIPAddressField() # field to store IP addresses   
    timestamp = models.DateTimeField(auto_now_add=True) # field to store timestamp of the request
    path = models.CharField(max_length=255) # field to store the requested path

    def __str__(self): # string representation of the model instance
        return f"{self.ip_address} - {self.path} @ {self.timestamp}"

# Create your models here.

