import pandas as pd 
import streamlit as st

stops = ["Ratnapark", "Maitighar", "New Baneshwor", "Tinkune", "Koteshwor"]
model = pd.read_csv("model.csv")

st.title("Kathmandu Bus Arrival Predictor")
st.warning("Bus trips are simulated. ")
now = st.selectbox("Bus is at", stops[:-1])
goal = st.selectbox("Your stop", stops[stops.index(now) + 1:])
hour = st.slider("Hour of day", 6, 20, 9)

part = model[(model.hour == hour)
            & (model.segment >= stops.index(now))
            & (model.segment < stops.index(goal))]
st.metric("Arrives in about", f"{part.pred.sum():0f} minutes")
