import streamlit as st
import pandas as pd
import pickle

st.title("Solar Power Generation Prediction App")

with open('model.pkl','rb') as f:
    model = pickle.load(f)

cols = ['distance-to-solar-noon','temperature','wind-direction','wind-speed','sky-cover',
        'visibility','humidity','average-wind-speed','average-pressure']

inputs = []
for c in cols:
    inputs.append(st.number_input(c, 0.0))

if st.button("Predict"):
    df = pd.DataFrame([inputs], columns=cols)
    pred = model.predict(df)[0]
    st.success(f"Predicted Power Generated: {pred}")