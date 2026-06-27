from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Avg
from django.core.paginator import Paginator
from django.http import JsonResponse
from .models import Property, PropertyImage, SavedProperty, Review, NeighbourhoodAnalytics
from .forms import PropertyForm, PropertyImageForm, PropertySearchForm, ReviewForm
from .utils import predict_price, calculate_emi, investment_returns
from messaging.models import Message

def home(request):
    featured = Property.objects.filter(status='active', is_verified=True).order_by('-created_at')[:6]
    cities = Property.objects.filter(status='active').values_list('city', flat=True).distinct()
    search_form = PropertySearchForm()
    return render(request, 'properties/home.html', {
        'featured': featured, 'cities': cities, 'search_form': search_form
    })

def property_list(request):
    form = PropertySearchForm(request.GET)
    properties = Property.objects.filter(status='active')

    if form.is_valid():
        d = form.cleaned_data
        if d.get('city'): properties = properties.filter(city__icontains=d['city'])
        if d.get('locality'): properties = properties.filter(locality__icontains=d['locality'])
        if d.get('property_type'): properties = properties.filter(property_type=d['property_type'])
        if d.get('listing_type'): properties = properties.filter(listing_type=d['listing_type'])
        if d.get('min_price'): properties = properties.filter(price__gte=d['min_price'])
        if d.get('max_price'): properties = properties.filter(price__lte=d['max_price'])
        if d.get('min_area'): properties = properties.filter(area_sqft__gte=d['min_area'])
        if d.get('max_area'): properties = properties.filter(area_sqft__lte=d['max_area'])
        if d.get('bedrooms'): properties = properties.filter(bedrooms=d['bedrooms'])
        if d.get('furnishing'): properties = properties.filter(furnishing=d['furnishing'])

    properties = properties.order_by('-created_at')
    paginator = Paginator(properties, 12)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'properties/list.html', {'page_obj': page_obj, 'form': form, 'total': properties.count()})

def property_detail(request, pk):
    prop = get_object_or_404(Property, pk=pk)
    prop.views_count += 1
    prop.save(update_fields=['views_count'])

    is_saved = False
    if request.user.is_authenticated:
        is_saved = SavedProperty.objects.filter(user=request.user, property=prop).exists()

    reviews = prop.reviews.all()
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    review_form = ReviewForm()

    # Neighbourhood analytics
    neighbourhood = NeighbourhoodAnalytics.objects.filter(
        locality__icontains=prop.locality, city__icontains=prop.city
    ).first()

    # Investment calc
    inv = investment_returns(float(prop.price), 5)
    emi = calculate_emi(float(prop.price) * 0.8, 8.5, 20)  # 80% loan, 8.5% rate, 20 years

    return render(request, 'properties/detail.html', {
        'property': prop, 'is_saved': is_saved, 'reviews': reviews,
        'avg_rating': round(avg_rating, 1), 'review_form': review_form,
        'neighbourhood': neighbourhood, 'investment': inv, 'emi': emi
    })

@login_required
def property_create(request):
    if request.method == 'POST':
        form = PropertyForm(request.POST)
        if form.is_valid():
            prop = form.save(commit=False)
            prop.owner = request.user
            prop.save()
            # Handle multiple images
            for img in request.FILES.getlist('images'):
                PropertyImage.objects.create(property=prop, image=img)
            messages.success(request, 'Property listed successfully!')
            return redirect('property_detail', pk=prop.pk)
    else:
        form = PropertyForm()
    return render(request, 'properties/create.html', {'form': form})

@login_required
def property_edit(request, pk):
    prop = get_object_or_404(Property, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = PropertyForm(request.POST, instance=prop)
        if form.is_valid():
            form.save()
            messages.success(request, 'Property updated!')
            return redirect('property_detail', pk=prop.pk)
    else:
        form = PropertyForm(instance=prop)
    return render(request, 'properties/edit.html', {'form': form, 'property': prop})

@login_required
def property_delete(request, pk):
    prop = get_object_or_404(Property, pk=pk, owner=request.user)
    if request.method == 'POST':
        prop.delete()
        messages.success(request, 'Property deleted.')
        return redirect('my_properties')
    return render(request, 'properties/delete_confirm.html', {'property': prop})

@login_required
def save_property(request, pk):
    prop = get_object_or_404(Property, pk=pk)
    obj, created = SavedProperty.objects.get_or_create(user=request.user, property=prop)
    if not created:
        obj.delete()
        return JsonResponse({'saved': False})
    return JsonResponse({'saved': True})

@login_required
def saved_properties(request):
    saved = SavedProperty.objects.filter(user=request.user).select_related('property')
    return render(request, 'properties/saved.html', {'saved': saved})

@login_required
def my_properties(request):
    props = Property.objects.filter(owner=request.user).order_by('-created_at')
    return render(request, 'properties/my_properties.html', {'properties': props})

@login_required
def add_review(request, pk):
    prop = get_object_or_404(Property, pk=pk)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.property = prop
            review.user = request.user
            review.save()
            messages.success(request, 'Review added!')
    return redirect('property_detail', pk=pk)

def price_predictor(request):
    result = None
    if request.method == 'POST':
        result = predict_price(
            area_sqft=float(request.POST.get('area_sqft', 1000)),
            bedrooms=int(request.POST.get('bedrooms', 2)),
            bathrooms=int(request.POST.get('bathrooms', 1)),
            city=request.POST.get('city', 'pune'),
            locality=request.POST.get('locality', ''),
            furnishing=request.POST.get('furnishing', 'unfurnished'),
            property_type=request.POST.get('property_type', 'apartment')
        )
    return render(request, 'properties/price_predictor.html', {'result': result})

def investment_calculator(request):
    result = None
    emi_result = None
    if request.method == 'POST':
        price = float(request.POST.get('price', 5000000))
        years = int(request.POST.get('years', 5))
        appreciation = float(request.POST.get('appreciation', 7))
        loan_percent = float(request.POST.get('loan_percent', 80))
        interest_rate = float(request.POST.get('interest_rate', 8.5))
        loan_years = int(request.POST.get('loan_years', 20))
        result = investment_returns(price, years, appreciation)
        loan_amount = price * loan_percent / 100
        emi_result = calculate_emi(loan_amount, interest_rate, loan_years)
    return render(request, 'properties/investment_calculator.html', {'result': result, 'emi': emi_result})

def neighbourhood_analytics(request):
    city = request.GET.get('city', '')
    analytics = NeighbourhoodAnalytics.objects.all()
    if city:
        analytics = analytics.filter(city__icontains=city)
    return render(request, 'properties/neighbourhood.html', {'analytics': analytics, 'city': city})
