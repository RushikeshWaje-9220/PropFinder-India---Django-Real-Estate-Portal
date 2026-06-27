import numpy as np

def predict_price(area_sqft, bedrooms, bathrooms, city, locality, furnishing, property_type):
    """
    Simple price prediction using rule-based logic.
    In production, replace with a trained ML model (Random Forest / XGBoost).
    """
    # Base price per sqft by city (approximate INR values)
    city_multiplier = {
        'mumbai': 25000, 'delhi': 18000, 'bangalore': 15000,
        'pune': 10000, 'hyderabad': 9000, 'chennai': 8000,
        'kolkata': 6000, 'ahmedabad': 5500, 'surat': 5000,
    }
    base_price_sqft = city_multiplier.get(city.lower(), 7000)

    # Property type adjustment
    type_multiplier = {
        'villa': 1.4, 'house': 1.2, 'apartment': 1.0,
        'commercial': 1.3, 'plot': 0.8, 'pg': 0.5
    }
    type_factor = type_multiplier.get(property_type, 1.0)

    # Furnishing adjustment
    furnishing_bonus = {'furnished': 0.15, 'semi': 0.07, 'unfurnished': 0}
    furnishing_factor = 1 + furnishing_bonus.get(furnishing, 0)

    # Bedroom premium
    bedroom_factor = 1 + (bedrooms - 1) * 0.05

    predicted_price = (
        area_sqft * base_price_sqft * type_factor * furnishing_factor * bedroom_factor
    )

    # Return range (±10%)
    low = round(predicted_price * 0.90)
    high = round(predicted_price * 1.10)
    return {'low': low, 'mid': round(predicted_price), 'high': high}


def calculate_emi(principal, annual_rate_percent, years):
    """Calculate monthly EMI for home loan."""
    r = annual_rate_percent / 12 / 100
    n = years * 12
    if r == 0:
        return round(principal / n, 2)
    emi = principal * r * (1 + r) ** n / ((1 + r) ** n - 1)
    return round(emi, 2)


def investment_returns(purchase_price, years, annual_appreciation_percent=7):
    """Calculate expected investment returns."""
    future_value = purchase_price * ((1 + annual_appreciation_percent / 100) ** years)
    profit = future_value - purchase_price
    roi_percent = (profit / purchase_price) * 100
    return {
        'future_value': round(future_value),
        'profit': round(profit),
        'roi_percent': round(roi_percent, 2),
        'years': years
    }
