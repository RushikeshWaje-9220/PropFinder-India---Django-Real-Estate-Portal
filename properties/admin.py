from django.contrib import admin
from .models import Property, PropertyImage, SavedProperty, Review, NeighbourhoodAnalytics

class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ['title', 'city', 'listing_type', 'property_type', 'price', 'status', 'is_verified']
    list_filter = ['listing_type', 'property_type', 'status', 'city', 'is_verified']
    search_fields = ['title', 'city', 'locality']
    inlines = [PropertyImageInline]
    list_editable = ['is_verified', 'status']

@admin.register(NeighbourhoodAnalytics)
class NeighbourhoodAdmin(admin.ModelAdmin):
    list_display = ['locality', 'city', 'avg_price_per_sqft', 'safety_score']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['property', 'user', 'rating']
