from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    #adding a slug for cleaner URLs
    slug = models.SlugField(max_length=100, unique=True)

    def __str__(self):
        return self.name #why use this here ?

class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='productImages/')
    category = models.ForeignKey(Category, on_delete= models.CASCADE) #what is this ?
    seller = models.ForeignKey(User, on_delete=models.CASCADE)# what and why ?
    is_sold = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add= True)

    def __str__(self):
        return self.name #why use this here ?
    
class Order(models.Model):
        """
        Represents an order placed by a user for a single product.
        """
        # Define choices for the order status field
        STATUS_CHOICES = (
            ('Processing', 'Processing'),
            ('Shipped', 'Shipped'),
            ('Delivered', 'Delivered'),
            ('Cancelled', 'Cancelled'),
        )
    
        # --- Core Fields ---
        
        # The user who bought the item. If the user is deleted, their orders are also deleted.
        buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    
        # The product being purchased. A OneToOneField ensures a product can only be sold once.
        # If the product is deleted, this order is also deleted.
        product = models.OneToOneField('Product', on_delete=models.CASCADE)
    
        # The date and time the order was placed. Automatically set to now when the order is created.
        ordered_date = models.DateTimeField(auto_now_add=True)
        
        # The current status of the order, using the choices defined above.
        status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Processing')
    
        # --- Django Best Practices ---
    
        def __str__(self):
            """
            Returns a human-readable string representation of the order,
            which is useful in the Django admin interface.
            """
            return f'Order #{self.id} - {self.product.name} for {self.buyer.username}'
