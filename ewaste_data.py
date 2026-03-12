"""
Data module for E-Waste Recycling Advisor
Contains device database, recycling information, and environmental impact data
"""

import pandas as pd
import numpy as np

# Device database with recycling information
DEVICE_DATABASE = {
    "Mobile Phone": {
        "hazardous_materials": ["Lithium Battery", "Lead", "Mercury", "Cadmium"],
        "recyclable_materials": ["Gold", "Silver", "Copper", "Plastic", "Glass"],
        "recycling_method": "Certified e-waste recycling center - Precious metal recovery and battery recycling",
        "co2_savings_kg": 15.5,
        "toxic_waste_reduction_kg": 3.2,
        "recoverable_materials_kg": {"Plastic": 0.3, "Metal": 0.4, "Glass": 0.1, "Other": 0.2}
    },
    "Laptop": {
        "hazardous_materials": ["Lithium Battery", "Lead", "Mercury", "Brominated Flame Retardants"],
        "recyclable_materials": ["Aluminum", "Copper", "Steel", "Plastic", "Circuit Boards"],
        "recycling_method": "Dismantling and component recovery at certified facility",
        "co2_savings_kg": 28.7,
        "toxic_waste_reduction_kg": 5.8,
        "recoverable_materials_kg": {"Plastic": 0.8, "Metal": 1.2, "Glass": 0.2, "Other": 0.5}
    },
    "Desktop Computer": {
        "hazardous_materials": ["Lead", "Mercury", "Cadmium", "Beryllium"],
        "recyclable_materials": ["Steel", "Aluminum", "Copper", "Plastic", "Glass"],
        "recycling_method": "Component separation and material recovery facility",
        "co2_savings_kg": 45.2,
        "toxic_waste_reduction_kg": 8.5,
        "recoverable_materials_kg": {"Plastic": 1.5, "Metal": 3.0, "Glass": 0.5, "Other": 1.0}
    },
    "Tablet": {
        "hazardous_materials": ["Lithium Battery", "Lead", "Mercury"],
        "recyclable_materials": ["Aluminum", "Copper", "Plastic", "Glass"],
        "recycling_method": "Battery removal and precious metal recovery",
        "co2_savings_kg": 12.3,
        "toxic_waste_reduction_kg": 2.4,
        "recoverable_materials_kg": {"Plastic": 0.2, "Metal": 0.3, "Glass": 0.1, "Other": 0.1}
    },
    "Television": {
        "hazardous_materials": ["Lead", "Mercury", "Cadmium", "Phosphor"],
        "recyclable_materials": ["Glass", "Copper", "Aluminum", "Plastic"],
        "recycling_method": "CRT/LCD recycling with proper hazardous material handling",
        "co2_savings_kg": 52.8,
        "toxic_waste_reduction_kg": 12.5,
        "recoverable_materials_kg": {"Plastic": 2.0, "Metal": 1.5, "Glass": 3.0, "Other": 0.5}
    },
    "Battery": {
        "hazardous_materials": ["Lithium", "Lead", "Cadmium", "Electrolyte"],
        "recyclable_materials": ["Lithium", "Cobalt", "Nickel", "Copper"],
        "recycling_method": "Specialized battery recycling facility - never dispose in regular trash",
        "co2_savings_kg": 8.5,
        "toxic_waste_reduction_kg": 4.5,
        "recoverable_materials_kg": {"Metal": 0.5, "Plastic": 0.1, "Other": 0.2}
    },
    "Charger": {
        "hazardous_materials": ["Lead", "Circuit Board Components"],
        "recyclable_materials": ["Copper", "Plastic", "Steel"],
        "recycling_method": "E-waste recycling bin or electronic store take-back program",
        "co2_savings_kg": 3.2,
        "toxic_waste_reduction_kg": 0.8,
        "recoverable_materials_kg": {"Plastic": 0.1, "Metal": 0.2, "Other": 0.05}
    },
    "Headphones": {
        "hazardous_materials": ["Circuit Board Components", "Magnets"],
        "recyclable_materials": ["Plastic", "Copper", "Steel", "Magnets"],
        "recycling_method": "E-waste recycling or electronics store collection",
        "co2_savings_kg": 2.5,
        "toxic_waste_reduction_kg": 0.5,
        "recoverable_materials_kg": {"Plastic": 0.15, "Metal": 0.1, "Other": 0.05}
    },
    "Printer": {
        "hazardous_materials": ["Toner", "Ink Cartridges", "Circuit Boards"],
        "recyclable_materials": ["Plastic", "Steel", "Aluminum", "Copper"],
        "recycling_method": "Manufacturer take-back program or certified e-waste center",
        "co2_savings_kg": 18.5,
        "toxic_waste_reduction_kg": 4.2,
        "recoverable_materials_kg": {"Plastic": 1.0, "Metal": 1.5, "Glass": 0.2, "Other": 0.3}
    },
    "Other Electronics": {
        "hazardous_materials": ["Circuit Boards", "Batteries (if present)", "Various Metals"],
        "recyclable_materials": ["Plastic", "Metal", "Glass"],
        "recycling_method": "Check with local e-waste facility for proper disposal",
        "co2_savings_kg": 10.0,
        "toxic_waste_reduction_kg": 2.0,
        "recoverable_materials_kg": {"Plastic": 0.5, "Metal": 0.5, "Glass": 0.2, "Other": 0.3}
    }
}

# Condition-based recommendations
CONDITION_RECOMMENDATIONS = {
    "Working": {
        "action": "Reuse or Donate",
        "description": "Device is fully functional and can be reused",
        "impact": "Extends product life and reduces e-waste",
        "icon": "🔄"
    },
    "Partially Working": {
        "action": "Repair",
        "description": "Consider repair at authorized service center",
        "impact": "Repair saves resources and reduces waste",
        "icon": "🔧"
    },
    "Not Working": {
        "action": "Recycle",
        "description": "Take to certified e-waste recycling center",
        "impact": "Proper recycling recovers valuable materials",
        "icon": "♻️"
    },
    "Completely Damaged": {
        "action": "Safe Disposal",
        "description": "Handle with care - hazardous materials may be exposed",
        "impact": "Prevents toxic materials from entering environment",
        "icon": "⚠️"
    }
}

# Battery condition recommendations
BATTERY_RECOMMENDATIONS = {
    "Good": {
        "action": "Continue use or recycle separately",
        "warning": "No immediate hazards"
    },
    "Weak": {
        "action": "Replace and recycle old battery",
        "warning": "Handle with care"
    },
    "Swollen": {
        "action": "IMMEDIATE SAFE DISPOSAL REQUIRED",
        "warning": "Fire hazard - keep away from flammable materials"
    },
    "Removed": {
        "action": "Recycle separately if available",
        "warning": "Check if battery was disposed properly"
    }
}

# Sample recycling centers (for demo purposes)
RECYCLING_CENTERS = {
    "New York": [
        {"name": "Lower East Side Ecology Center", "lat": 40.7128, "lon": -74.0060, "address": "469 W 125th St, New York, NY 10027"},
        {"name": "Best Buy Take-Back", "lat": 40.7589, "lon": -73.9790, "address": "1280 Lexington Ave, New York, NY 10028"},
        {"name": "Staples Recycling", "lat": 40.7614, "lon": -73.9776, "address": "1060 3rd Ave, New York, NY 10065"}
    ],
    "Los Angeles": [
        {"name": "LA City E-Waste Center", "lat": 34.0522, "lon": -118.2437, "address": "221 S Grand Ave, Los Angeles, CA 90012"},
        {"name": "Electronic Recyclers International", "lat": 34.0736, "lon": -118.4004, "address": "8840 Wilshire Blvd, Beverly Hills, CA 90211"}
    ],
    "Chicago": [
        {"name": "Chicago E-Waste Recycling", "lat": 41.8781, "lon": -87.6298, "address": "121 N LaSalle St, Chicago, IL 60602"},
        {"name": "Best Buy Recycling", "lat": 41.8967, "lon": -87.6244, "address": "830 N Michigan Ave, Chicago, IL 60611"}
    ]
}

# Default centers for other cities
DEFAULT_CENTERS = [
    {"name": "Local E-Waste Facility", "lat": 40.7128, "lon": -74.0060, "address": "Check local listings"},
    {"name": "Electronics Store Take-Back", "lat": 40.7589, "lon": -73.9851, "address": "Participating retailers"},
    {"name": "Municipal Recycling Center", "lat": 40.7614, "lon": -73.9776, "address": "City recycling facility"}
]

def get_device_info(device_name):
    """Get recycling information for a specific device"""
    return DEVICE_DATABASE.get(device_name, DEVICE_DATABASE["Other Electronics"])

def get_recommendation(condition, battery_condition, device_age):
    """Generate AI recommendation based on inputs"""
    
    condition_info = CONDITION_RECOMMENDATIONS.get(condition, CONDITION_RECOMMENDATIONS["Not Working"])
    battery_info = BATTERY_RECOMMENDATIONS.get(battery_condition, BATTERY_RECOMMENDATIONS["Good"])
    
    # Determine best action based on combination of factors
    if battery_condition == "Swollen":
        best_action = "IMMEDIATE SAFE DISPOSAL"
        action_desc = "Fire hazard - contact hazardous waste disposal immediately"
        impact = "Prevents potential fires and toxic leakage"
    elif condition == "Working" and device_age < 3:
        best_action = "Continue Using / Resell"
        action_desc = "Device still has useful life"
        impact = "Extends product lifecycle and reduces demand for new devices"
    elif condition == "Working" and device_age >= 3:
        best_action = "Donate or Sell"
        action_desc = "Consider giving to schools, charities, or reselling"
        impact = "Provides affordable technology to others and reduces e-waste"
    elif condition == "Partially Working":
        best_action = "Repair"
        action_desc = "Take to authorized service center or repair café"
        impact = "Repair saves resources and is more sustainable than replacement"
    elif condition == "Not Working":
        best_action = "Certified Recycling"
        action_desc = "Take to certified e-waste recycling facility"
        impact = "Recovers valuable materials and prevents toxic pollution"
    else:  # Completely Damaged
        best_action = "Hazardous Waste Disposal"
        action_desc = "Handle with protective equipment, contact specialized facility"
        impact = "Prevents environmental contamination from hazardous materials"
    
    # Check for battery warning
    battery_warning = battery_info["warning"] if battery_info["warning"] != "No immediate hazards" else None
    
    return {
        "condition_action": condition_info["action"],
        "condition_description": condition_info["description"],
        "condition_impact": condition_info["impact"],
        "battery_action": battery_info["action"],
        "battery_warning": battery_warning,
        "best_action": best_action,
        "action_description": action_desc,
        "environmental_impact": impact,
        "icon": condition_info["icon"]
    }

def get_ewaste_statistics():
    """Generate statistics for visualizations"""
    
    # E-waste categories distribution data
    categories = ['Mobile Phones', 'Laptops', 'TVs', 'Small IT', 'Large Appliances', 'Batteries']
    values = [25, 18, 15, 22, 12, 8]
    
    df_categories = pd.DataFrame({
        'Category': categories,
        'Percentage': values
    })
    
    # Recycling vs Landfill data
    years = ['2018', '2019', '2020', '2021', '2022', '2023']
    recycling_rate = [15, 17, 20, 22, 25, 28]
    landfill_rate = [85, 83, 80, 78, 75, 72]
    
    df_recycling = pd.DataFrame({
        'Year': years,
        'Recycling Rate (%)': recycling_rate,
        'Landfill Rate (%)': landfill_rate
    })
    
    # Materials recovered data
    materials = ['Steel', 'Copper', 'Aluminum', 'Plastic', 'Glass', 'Precious Metals']
    recovery_rates = [85, 70, 65, 30, 55, 95]  # Percentage recovered
    
    df_materials = pd.DataFrame({
        'Material': materials,
        'Recovery Rate (%)': recovery_rates
    })
    
    return df_categories, df_recycling, df_materials

def calculate_environmental_impact(device, age, condition):
    """Calculate environmental impact based on device and condition"""
    
    device_info = DEVICE_DATABASE.get(device, DEVICE_DATABASE["Other Electronics"])
    
    # Base savings from device data
    base_co2 = device_info["co2_savings_kg"]
    base_toxic = device_info["toxic_waste_reduction_kg"]
    
    # Adjust based on condition
    condition_multiplier = {
        "Working": 0.8,  # Less impact if still working (reuse is better)
        "Partially Working": 0.9,
        "Not Working": 1.0,
        "Completely Damaged": 1.1  # More hazardous if damaged
    }
    
    multiplier = condition_multiplier.get(condition, 1.0)
    
    # Age factor (older devices may have more hazardous materials)
    age_factor = 1 + (age / 100)  # Slight increase for older devices
    
    co2_prevented = round(base_co2 * multiplier * age_factor, 2)
    toxic_reduced = round(base_toxic * multiplier * age_factor, 2)
    materials_recovered = round(sum(device_info["recoverable_materials_kg"].values()) * multiplier, 2)
    
    return co2_prevented, toxic_reduced, materials_recovered, device_info["recoverable_materials_kg"]

def get_recycling_centers(city):
    """Get recycling centers for a city"""
    city_lower = city.lower()
    
    # Check if city exists in our database
    for key in RECYCLING_CENTERS:
        if key.lower() == city_lower:
            return RECYCLING_CENTERS[key]
    
    # Return default centers if city not found
    return DEFAULT_CENTERS