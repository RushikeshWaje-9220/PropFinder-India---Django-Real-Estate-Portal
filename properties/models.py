from django.db import models
from django.conf import settings

class Property(models.Model):
    PROPERTY_TYPES = (
        ('apartment', 'Apartment'),
        ('house', 'Independent House'),
        ('villa', 'Villa'),
        ('plot', 'Plot/Land'),
        ('commercial', 'Commercial'),
        ('pg', 'PG/Hostel'),
    )
    LISTING_TYPES = (
        ('sale', 'For Sale'),
        ('rent', 'For Rent'),
        ('lease', 'For Lease'),
    )
    FURNISHING = (
        ('unfurnished', 'Unfurnished'),
        ('semi', 'Semi-Furnished'),
        ('furnished', 'Fully Furnished'),
    )
    STATUS = (
        ('active', 'Active'),
        ('sold', 'Sold'),
        ('rented', 'Rented'),
        ('inactive', 'Inactive'),
    )

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='properties')
    title = models.CharField(max_length=200)
    description = models.TextField()
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES)
    listing_type = models.CharField(max_length=10, choices=LISTING_TYPES)
    price = models.DecimalField(max_digits=15, decimal_places=2)
    area_sqft = models.DecimalField(max_digits=10, decimal_places=2)
    bedrooms = models.IntegerField(default=1)
    bathrooms = models.IntegerField(default=1)
    balconies = models.IntegerField(default=0)
    floor_number = models.IntegerField(default=0)
    total_floors = models.IntegerField(default=1)
    furnishing = models.CharField(max_length=15, choices=FURNISHING, default='unfurnished')
    parking = models.BooleanField(default=False)
    # Location
    address = models.TextField()
    city = models.CharField(max_length=100)
    locality = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    # Amenities
    gym = models.BooleanField(default=False)
    swimming_pool = models.BooleanField(default=False)
    security = models.BooleanField(default=False)
    power_backup = models.BooleanField(default=False)
    lift = models.BooleanField(default=False)
    club_house = models.BooleanField(default=False)
    # Extra
    status = models.CharField(max_length=10, choices=STATUS, default='active')
    is_verified = models.BooleanField(default=False)
    views_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.city}"

    @property
    def price_per_sqft(self):
        if self.area_sqft:
            return round(self.price / self.area_sqft, 2)
        return 0

class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='properties/')
    is_primary = models.BooleanField(default=False)
    uploaded_at = models.DateTimeField(auto_now_add=True)

class SavedProperty(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'property')

class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('property', 'user')

class NeighbourhoodAnalytics(models.Model):
    locality = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    avg_price_per_sqft = models.DecimalField(max_digits=10, decimal_places=2)
    schools_nearby = models.IntegerField(default=0)
    hospitals_nearby = models.IntegerField(default=0)
    malls_nearby = models.IntegerField(default=0)
    metro_distance_km = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    safety_score = models.IntegerField(default=5)  # 1-10
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.locality}, {self.city}"
