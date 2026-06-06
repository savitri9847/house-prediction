import streamlit as st
import joblib
import numpy as np

# Load Model
model = joblib.load("house_price_model.pkl")

st.title(" House Price Prediction System")

st.write("Enter house details below")

# User Inputs
MedInc = st.number_input("Median Income", value=5.0)
HouseAge = st.number_input("House Age", value=20.0)
AveRooms = st.number_input("Average Rooms", value=6.0)
AveBedrms = st.number_input("Average Bedrooms", value=1.0)
Population = st.number_input("Population", value=1000.0)
AveOccup = st.number_input("Average Occupancy", value=3.0)
Latitude = st.number_input("Latitude", value=34.0)
Longitude = st.number_input("Longitude", value=-118.0)

if st.button("Predict Price"):

    data = np.array([[
        MedInc,
        HouseAge,
        AveRooms,
        AveBedrms,
        Population,
        AveOccup,
        Latitude,
        Longitude
    ]])

    prediction = model.predict(data)[0]

    usd_price = prediction * 100000
    inr_price = usd_price * 86

    st.success(f"Predicted Price (USD): ${usd_price:,.2f}")
    st.success(f"Predicted Price (INR): ₹{inr_price:,.0f}")
    st.success(f"{inr_price/10000000:.2f} Crore")
    
    