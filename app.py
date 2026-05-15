import streamlit as st
import pandas as pd
import joblib

# Load the saved model and columns
model = joblib.load('house_model.pkl')
model_columns = joblib.load('model_columns.pkl')

st.title("🏡 Ames House Price Predictor")
st.write("Enter the details of the house to get an estimated sale price.")

# 1. Create Input Fields for the User
# (Start with the most important features we found earlier)
area = st.number_input("Total Living Area (sq ft)", value=1500)
quality = st.slider("Overall Quality (1-10)", 1, 10, 5)
year = st.number_input("Year Built", value=2000)

# 2. When the user clicks the button
if st.button("Predict Price"):
    # Create a DataFrame with 0s for all 256 columns
    input_data = pd.DataFrame(0, index=[0], columns=model_columns)
    
    # Fill in the user's inputs (match these to your column names exactly!)
    # Tip: Use df.columns to check exact names if you renamed them
    if 'GrLivArea' in model_columns: input_data['GrLivArea'] = area
    if 'OverallQual' in model_columns: input_data['OverallQual'] = quality
    if 'YearBuilt' in model_columns: input_data['YearBuilt'] = year
    
    # 3. Make the prediction
    prediction = model.predict(input_data)
    
    st.success(f"The estimated price for this house is: ${prediction[0]:,.2f}")
    st.success(f"The estimated price for this house is: ${prediction[0]:,.2f}")