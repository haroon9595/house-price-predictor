import streamlit as st
import pandas as pd
import numpy as np
import pickle

# ============================================
# Page Configuration
# ============================================
st.set_page_config(
    page_title="House Price Predictor | Premium",
    page_icon="🏠",
    layout="wide"
)

# ============================================
# High-Visibility Luxury Design CSS
# ============================================
st.markdown("""
    <style>
    /* Background with Increased Overlay (Dimmed for Visibility) */
    .stApp {
        background: linear-gradient(rgba(0, 0, 0, 0.65), rgba(0, 0, 0, 0.65)), 
                    url('https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1920&q=80');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }

    /* Main Container with stronger Glass effect */
    .glass-card {
        background: rgba(10, 10, 15, 0.85); 
        backdrop-filter: blur(25px);
        -webkit-backdrop-filter: blur(25px);
        border-radius: 30px;
        border: 1px solid rgba(255, 255, 255, 0.15);
        padding: 50px;
        box-shadow: 0 40px 80px rgba(0, 0, 0, 0.8);
        color: #ffffff;
        max-width: 1100px;
        margin: auto;
    }

    /* Feature Group Styling */
    .feature-group {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 20px;
        margin-bottom: 20px;
        transition: 0.3s;
    }
    .feature-group:hover {
        border-color: #3b82f6;
        background: rgba(59, 130, 246, 0.1);
    }

    /* Professional Button */
    .stButton>button {
        background: linear-gradient(135deg, #3b82f6 0%, #10b981 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 60px !important;
        padding: 1.2rem 3rem !important;
        font-size: 22px !important;
        font-weight: 800 !important;
        text-transform: uppercase;
        width: 100%;
        box-shadow: 0 15px 30px rgba(59, 130, 246, 0.5) !important;
    }

    /* Price Result Box */
    .price-box {
        background: rgba(16, 185, 129, 0.25);
        border-radius: 25px;
        border: 2px solid #10b981;
        padding: 40px;
        text-align: center;
        margin-top: 35px;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
    }

    /* Critical: Strong Shadows for Text Visibility */
    h1, h2, h3, p, label, .stMarkdown {
        color: #ffffff !important;
        text-shadow: 2px 2px 8px #000000, 0px 0px 5px rgba(0,0,0,0.5) !important;
    }

    .section-title {
        color: #60a5fa !important;
        font-size: 1.5rem;
        font-weight: 900;
        margin-bottom: 20px;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    </style>
    """, unsafe_allow_html=True)

# ============================================
# Asset Loading
# ============================================
@st.cache_resource
def load_assets():
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    return model, scaler

try:
    model, scaler = load_assets()
except Exception:
    st.error("Error: Please check if 'model.pkl' and 'scaler.pkl' are in the root directory.")
    st.stop()

# ============================================
# Header Section
# ============================================
st.markdown("""
    <div style='text-align: center; padding-bottom: 50px;'>
        <h1 style='font-size: 4.8rem; margin-bottom: 10px;'>🏠 House Price Predictor</h1>
        <p style='font-size: 1.5rem; font-weight: 500; color: #cbd5e1 !important;'>
            Premium Machine Learning Valuations for the Modern Market
        </p>
    </div>
""", unsafe_allow_html=True)

# ============================================
# Main Form Container
# ============================================
with st.container():
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="section-title">📐 Structural Layout</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="feature-group">📏 <b>Area in Square Feet</b>', unsafe_allow_html=True)
        area = st.number_input("sqft", 500, 20000, 5000, step=100, label_visibility="collapsed", key="area")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="feature-group">🛌 <b>Total Bedrooms</b>', unsafe_allow_html=True)
        bedrooms = st.segmented_control("bed", [1, 2, 3, 4, 5, 6], default=3, label_visibility="collapsed", key="bed")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="feature-group">🛁 <b>Total Bathrooms</b>', unsafe_allow_html=True)
        bathrooms = st.segmented_control("bath", [1, 2, 3, 4], default=2, label_visibility="collapsed", key="bath")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="section-title">🏢 Building Details</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="feature-group">🏗️ <b>Number of Stories</b>', unsafe_allow_html=True)
        stories = st.radio("story", [1, 2, 3, 4], horizontal=True, label_visibility="collapsed", key="story")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="feature-group">🚗 <b>Parking Capacity</b>', unsafe_allow_html=True)
        parking = st.select_slider("park", [0, 1, 2, 3], value=1, label_visibility="collapsed", key="park")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="feature-group">🛋️ <b>Furnishing Status</b>', unsafe_allow_html=True)
        furnishing = st.selectbox("furn", ["Unfurnished", "Semi-Furnished", "Furnished"], label_visibility="collapsed", key="furn")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">🌟 Premium Attributes</div>', unsafe_allow_html=True)
    
    t1, t2, t3, t4 = st.columns(4)
    with t1:
        st.markdown('<div class="feature-group">🛣️ <b>Main Road</b>', unsafe_allow_html=True)
        mainroad = st.toggle("Access", value=True, key="mr")
        st.markdown('</div>', unsafe_allow_html=True)
    with t2:
        st.markdown('<div class="feature-group">☕ <b>Guest Room</b>', unsafe_allow_html=True)
        guestroom = st.toggle("Include", key="gr")
        st.markdown('</div>', unsafe_allow_html=True)
    with t3:
        st.markdown('<div class="feature-group">❄️ <b>Air Con</b>', unsafe_allow_html=True)
        aircon = st.toggle("Central", value=True, key="ac")
        st.markdown('</div>', unsafe_allow_html=True)
    with t4:
        st.markdown('<div class="feature-group">📍 <b>Preferred</b>', unsafe_allow_html=True)
        prefarea = st.toggle("Prime", key="pa")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Predict Logic
    if st.button("Generate Market Valuation"):
        f_map = {"Unfurnished": 0, "Semi-Furnished": 1, "Furnished": 2}
        
        input_data = pd.DataFrame([{
            'area': area, 'bedrooms': bedrooms, 'bathrooms': bathrooms,
            'stories': stories, 'mainroad': int(mainroad), 'guestroom': int(guestroom),
            'airconditioning': int(aircon), 'parking': parking, 'prefarea': int(prefarea),
            'furnishingstatus': f_map[furnishing]
        }])

        prediction = model.predict(scaler.transform(input_data))[0]

        # Professional Price Result Box
        st.markdown(f"""
            <div class="price-box">
                <p style="color: #cbd5e1 !important; font-size: 1.3rem; text-transform: uppercase; font-weight: 700;">Valuation Result</p>
                <h1 style="color: #ffffff !important; font-size: 4.5rem; margin: 0; text-shadow: 4px 4px 15px #000 !important;">PKR {prediction:,.0f}</h1>
                <div style="display: flex; justify-content: center; gap: 20px; margin-top: 25px;">
                    <span style="background: #1e40af; color: white; padding: 10px 30px; border-radius: 50px; font-weight: 800; font-size: 1.4rem; box-shadow: 0 4px 15px rgba(0,0,0,0.5);">
                        {prediction/10000000:.2f} Crore
                    </span>
                    <span style="background: #065f46; color: white; padding: 10px 30px; border-radius: 50px; font-weight: 800; font-size: 1.4rem; box-shadow: 0 4px 15px rgba(0,0,0,0.5);">
                        {prediction/100000:.1f} Lakh
                    </span>
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ============================================
# Footer
# ============================================
st.markdown(f"<br><p style='text-align: center; color: #ffffff; font-weight: 900; font-size: 1.2rem; text-shadow: 2px 2px 10px #000;'>Engineered by Muhammad Haroon Rashid | 2026</p>", unsafe_allow_html=True)