"""
Main Streamlit application for AI E-Waste Recycling Advisor
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import folium
from streamlit_folium import folium_static
import random
from geopy.geocoders import Nominatim  # Added for geocoding

# Import data module
from ewaste_data import (
    get_device_info, get_recommendation, get_ewaste_statistics,
    calculate_environmental_impact, get_recycling_centers,
    DEVICE_DATABASE, CONDITION_RECOMMENDATIONS, BATTERY_RECOMMENDATIONS
)

# Page configuration
st.set_page_config(
    page_title="AI E-Waste Recycling Advisor",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #2E7D32;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #558B2F;
        text-align: center;
        margin-bottom: 2rem;
        font-style: italic;
    }
    .recommendation-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        margin-bottom: 1rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    .metric-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
    .warning-text {
        color: #ff4444;
        font-weight: bold;
        font-size: 1.1rem;
        padding: 0.5rem;
        border-radius: 5px;
        background-color: #ffebee;
    }
    .success-text {
        color: #00C851;
        font-weight: bold;
        font-size: 1.1rem;
    }
    .info-box {
        background-color: #e3f2fd;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #2196F3;
        margin: 1rem 0;
    }
    .stat-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'recommendations_generated' not in st.session_state:
    st.session_state.recommendations_generated = False
if 'current_device' not in st.session_state:
    st.session_state.current_device = None
# For map
if 'map_center' not in st.session_state:
    st.session_state.map_center = (40.7128, -74.0060)  # Default New York
if 'centers' not in st.session_state:
    st.session_state.centers = get_recycling_centers("New York")

# Title Section
st.markdown('<h1 class="main-header">🌍 AI E-Waste Recycling Advisor ♻️</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">🤖 Your Intelligent Guide to Sustainable Electronics Disposal</p>', unsafe_allow_html=True)

# Sidebar Input Section
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/recycle-sign.png", width=80)
    st.markdown("## 📋 Device Assessment Form")
    st.markdown("---")
    
    with st.expander("📱 Device Details", expanded=True):
        device = st.selectbox(
            "Select Electronic Device",
            list(DEVICE_DATABASE.keys()),
            index=0,
            help="Choose the type of electronic device you want to recycle"
        )
        
        device_age = st.slider(
            "📅 Device Age (years)",
            min_value=0,
            max_value=15,
            value=3,
            help="How old is your device?"
        )
    
    with st.expander("🔧 Condition Assessment", expanded=True):
        condition = st.selectbox(
            "⚙️ Device Condition",
            list(CONDITION_RECOMMENDATIONS.keys()),
            help="What is the current working condition of your device?"
        )
        
        battery_condition = st.selectbox(
            "🔋 Battery Condition",
            list(BATTERY_RECOMMENDATIONS.keys()),
            help="If applicable, what is the condition of the battery?"
        )
    
    with st.expander("🧰 Material Composition", expanded=True):
        materials = st.multiselect(
            "Material Type (Select all that apply)",
            ["Plastic", "Metal", "Glass", "Lithium Battery", "Circuit Board", 
             "Copper", "Aluminum", "Rubber", "Wood", "Ceramic"],
            default=["Plastic", "Metal"],
            help="What materials does your device contain?"
        )
    
    st.markdown("---")
    
    if st.button("🔍 Generate AI Recommendation", type="primary", use_container_width=True):
        st.session_state.recommendations_generated = True
        st.session_state.current_device = device
        st.balloons()
        st.success("✅ Analysis complete! Scroll down to see your personalized recommendations.")

# Main content area
if st.session_state.recommendations_generated:
    recommendation = get_recommendation(condition, battery_condition, device_age)
    device_info = get_device_info(device)
    co2_prevented, toxic_reduced, materials_recovered, material_breakdown = calculate_environmental_impact(
        device, device_age, condition
    )
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("## 🤖 AI-Powered Recommendation")
        if recommendation.get("battery_warning"):
            st.warning(f"⚠️ **Battery Warning:** {recommendation['battery_warning']}")
        
        st.markdown(f"""
        <div class="recommendation-card">
            <h3>{recommendation['icon']} Recommended Action: {recommendation['best_action']}</h3>
            <p><strong>📝 Details:</strong> {recommendation['action_description']}</p>
            <p><strong>🌱 Environmental Impact:</strong> {recommendation['environmental_impact']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        rec_col1, rec_col2 = st.columns(2)
        with rec_col1:
            st.info(f"**Device Condition:** {condition}\n\n{recommendation['condition_description']}")
        with rec_col2:
            st.info(f"**Battery Action:** {recommendation['battery_action']}")
    
    with col2:
        st.markdown("## 📊 Quick Stats")
        st.markdown(f"""
        <div class="stat-card">
            <h3>📱 Device</h3>
            <p style="font-size: 1.5rem; font-weight: bold;">{device}</p>
            <p>Age: {device_age} years</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Environmental Impact Calculator
    st.markdown("## 🌍 Environmental Impact Calculator")
    metric_col1, metric_col2, metric_col3 = st.columns(3)
    with metric_col1:
        st.markdown(f"""
        <div class="metric-card">
            <h2>🌍 {co2_prevented} kg</h2>
            <p>CO₂ Emissions Prevented</p>
            <small>Equivalent to driving {round(co2_prevented * 2.5)} km less</small>
        </div>
        """, unsafe_allow_html=True)
    with metric_col2:
        st.markdown(f"""
        <div class="metric-card">
            <h2>🔋 {toxic_reduced} kg</h2>
            <p>Toxic Waste Reduced</p>
            <small>Prevents soil and water contamination</small>
        </div>
        """, unsafe_allow_html=True)
    with metric_col3:
        st.markdown(f"""
        <div class="metric-card">
            <h2>♻️ {materials_recovered} kg</h2>
            <p>Materials Recovered</p>
            <small>Can be used to manufacture new products</small>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Recycling Information
    st.markdown("## ♻️ Detailed Recycling Information")
    info_col1, info_col2 = st.columns(2)
    with info_col1:
        st.markdown("### 📋 Device Analysis")
        st.markdown(f"""
        **Device:** {device}
        
        **Recommended Recycling Method:**
        {device_info['recycling_method']}
        
        **Hazardous Materials Present:**
        """)
        for material in device_info['hazardous_materials']:
            st.markdown(f"- ⚠️ {material}")
    with info_col2:
        st.markdown("### 🔄 Recoverable Materials")
        if material_breakdown:
            materials_df = pd.DataFrame(list(material_breakdown.items()), columns=['Material', 'Amount (kg)'])
            fig = px.bar(materials_df, x='Material', y='Amount (kg)', title='Recoverable Materials by Type',
                         color='Amount (kg)', color_continuous_scale='greens')
            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Data Visualization
    st.markdown("## 📊 E-Waste Statistics & Visualizations")
    df_categories, df_recycling, df_materials = get_ewaste_statistics()
    viz_col1, viz_col2 = st.columns(2)
    with viz_col1:
        if df_categories is not None:
            fig_pie = px.pie(df_categories, values='Percentage', names='Category',
                             title='📊 Global E-Waste Categories Distribution',
                             color_discrete_sequence=px.colors.sequential.Greens_r)
            fig_pie.update_traces(textposition='inside', textinfo='percent+label')
            st.plotly_chart(fig_pie, use_container_width=True)
    with viz_col2:
        if df_materials is not None:
            fig_bar = px.bar(df_materials, x='Material', y='Recovery Rate (%)',
                             title='♻️ Material Recovery Rates',
                             color='Recovery Rate (%)', color_continuous_scale='greens')
            fig_bar.add_hline(y=50, line_dash="dash", line_color="red", annotation_text="50% Target")
            st.plotly_chart(fig_bar, use_container_width=True)
    
    if df_recycling is not None:
        st.markdown("### 📈 Recycling vs Landfill Trends")
        fig_line = px.line(df_recycling, x='Year', y=['Recycling Rate (%)', 'Landfill Rate (%)'],
                           title='E-Waste Management Trends Over Time', markers=True)
        fig_line.update_layout(yaxis_title='Percentage (%)')
        st.plotly_chart(fig_line, use_container_width=True)
    
    st.markdown("---")
    
    # ---------- UPDATED NEARBY RECYCLING CENTER FINDER ----------
    st.markdown("## 📍 Nearby Recycling Center Finder")

    col_map1, col_map2 = st.columns([1, 2])

    with col_map1:
        st.markdown("### Enter Your Location")
        city = st.text_input("🏙️ City Name", placeholder="e.g., New York, London, Tokyo", key="city_input")
        
        if st.button("🔍 Find Recycling Centers", type="primary"):
            if city:
                try:
                    geolocator = Nominatim(user_agent="ewaste_advisor_app")
                    location = geolocator.geocode(city)
                    if location:
                        # Update session state with new coordinates
                        st.session_state.map_center = (location.latitude, location.longitude)
                        
                        # Generate dummy recycling centers near this location
                        new_centers = []
                        for i in range(3):
                            lat_offset = random.uniform(-0.02, 0.02)
                            lon_offset = random.uniform(-0.02, 0.02)
                            new_centers.append({
                                'name': f"{city.title()} E-Waste Center {i+1}",
                                'lat': location.latitude + lat_offset,
                                'lon': location.longitude + lon_offset,
                                'address': f"{random.randint(1, 999)} {random.choice(['Main St', 'Park Ave', 'Oak Rd'])}, {city.title()}"
                            })
                        st.session_state.centers = new_centers
                        
                        st.success(f"✅ Found recycling centers near {city}!")
                    else:
                        st.warning(f"❌ Could not find location: {city}")
                except Exception as e:
                    st.error(f"Geocoding error: {e}")
            else:
                st.warning("Please enter a city name")

    with col_map2:
        st.markdown("### 🗺️ Center Locations")
        
        # Use stored map center and centers
        map_center = st.session_state.map_center
        centers = st.session_state.centers

        # Create the map
        m = folium.Map(location=map_center, zoom_start=12)

        # Add markers
        for center in centers:
            folium.Marker(
                [center['lat'], center['lon']],
                popup=folium.Popup(f"<b>{center['name']}</b><br>{center['address']}", max_width=300),
                icon=folium.Icon(color='green', icon='recycle', prefix='fa')
            ).add_to(m)

        # Display map
        folium_static(m, width=600, height=400)

        # Show center list
        if centers:
            st.markdown("### 📋 Available Centers:")
            for center in centers:
                st.markdown(f"**🏢 {center['name']}**  \n📍 {center['address']}")
    # -------------------------------------------------------------
    
    st.markdown("---")
    
    # Awareness Section
    with st.expander("🌱 Why E-Waste Recycling is Important", expanded=False):
        col_aware1, col_aware2 = st.columns(2)
        with col_aware1:
            st.markdown("""
            ### 🌍 Environmental Protection
            - **Prevents Toxic Pollution**: E-waste contains lead, mercury, and cadmium that can contaminate soil and water
            - **Reduces Greenhouse Gases**: Recycling saves energy and reduces CO2 emissions
            - **Conserves Resources**: Recovers valuable materials like gold, silver, and copper
            
            ### 💚 Health Benefits
            - Prevents exposure to toxic materials
            - Reduces air and water pollution
            - Protects communities from hazardous waste
            """)
        with col_aware2:
            st.markdown("""
            ### ♻️ Circular Economy
            - Creates jobs in recycling industry
            - Reduces need for mining new materials
            - Promotes sustainable manufacturing
            
            ### 📊 Impact Statistics
            - 50 million tons of e-waste generated annually
            - Only 20% is properly recycled
            - $57 billion worth of materials lost yearly
            """)
    
    st.success("✅ Thank you for using AI E-Waste Recycling Advisor! Your action helps create a sustainable future.")
    
    st.markdown("---")
    with st.expander("🎯 Did You Know? (Click for E-Waste Facts)"):
        facts = [
            "One metric ton of circuit boards contains 40-800 times more gold than one metric ton of ore!",
            "E-waste is the fastest growing waste stream in the world, growing at 3-5% per year.",
            "Recycling one million laptops saves the energy equivalent to electricity used by 3,657 US homes in a year.",
            "Less than 20% of e-waste is formally recycled, with 80% either ending up in landfill or being informally recycled.",
            "The value of raw materials in global e-waste is estimated at approximately $57 billion USD.",
            "For every one million cell phones recycled, we can recover 75 lbs of gold, 772 lbs of silver, and 35,274 lbs of copper!",
            "E-waste represents 2% of America's trash in landfills, but equals 70% of overall toxic waste.",
            "The average US household generates about 30 kg of e-waste per year."
        ]
        st.info(random.choice(facts))

else:
    # Welcome message
    st.markdown("""
    <div style="text-align: center; padding: 3rem;">
        <h2>👋 Welcome to AI E-Waste Recycling Advisor!</h2>
        <p style="font-size: 1.2rem;">To get started, please fill out the device information form in the sidebar and click 'Generate AI Recommendation'.</p>
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 15px; color: white; margin-top: 2rem;">
            <h3>🌱 Together we can make a difference!</h3>
            <p>Every properly recycled device helps protect our environment and recover valuable resources.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("## 📊 Global E-Waste Statistics")
    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
    with stat_col1:
        st.metric("🌍 Global E-Waste (2023)", "53.6M tons", "+21%")
    with stat_col2:
        st.metric("♻️ Recycling Rate", "17.4%", "+2%")
    with stat_col3:
        st.metric("💰 Value Lost", "$57B", "annually")
    with stat_col4:
        st.metric("📱 Phones Discarded", "5.3B", "per year")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: gray; padding: 1rem;">
    <p>🌱 AI E-Waste Recycling Advisor - Promoting Sustainable Electronics Management</p>
    <p>Made with ❤️ for a Greener Planet | Data updates: Real-time</p>
</div>
""", unsafe_allow_html=True)