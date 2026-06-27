from django import forms
from .models import Property, PropertyImage, Review

class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        exclude = ['owner', 'status', 'is_verified', 'views_count', 'created_at', 'updated_at']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'address': forms.Textarea(attrs={'rows': 2}),
        }

class PropertyImageForm(forms.ModelForm):
    class Meta:
        model = PropertyImage
        fields = ['image', 'is_primary']

class PropertySearchForm(forms.Form):
    city = forms.CharField(required=False)
    locality = forms.CharField(required=False)
    property_type = forms.ChoiceField(choices=[('', 'All Types')] + list(Property.PROPERTY_TYPES), required=False)
    listing_type = forms.ChoiceField(choices=[('', 'Buy/Rent')] + list(Property.LISTING_TYPES), required=False)
    min_price = forms.DecimalField(required=False, min_value=0)
    max_price = forms.DecimalField(required=False, min_value=0)
    min_area = forms.DecimalField(required=False, min_value=0)
    max_area = forms.DecimalField(required=False, min_value=0)
    bedrooms = forms.IntegerField(required=False, min_value=0)
    furnishing = forms.ChoiceField(choices=[('', 'Any')] + list(Property.FURNISHING), required=False)

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
