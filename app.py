import streamlit as st
import pickle
import numpy as np

# Load the saved model
model = pickle.load(open(r'C:\Users\omkar joshi\DATA SCIENCE\linear_regression_model.pkl', 'rb'))

st.set_page_config(page_title="Salary Prediction App", page_icon="💼", layout="centered")

st.markdown("""
    <style>
        .main {
            background-color: #0E1117;
            color: #FAFAFA;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        h1 {
            text-align: center;
            color: #00C9A7;
        }
        .stButton button {
            background-color: #00C9A7;
            color: white;
            border-radius: 12px;
            height: 3em;
            width: 100%;
            font-size: 18px;
        }
        .stButton button:hover {
            background-color: #00B894;
            color: white;
        }
        .prediction-box {
            padding: 15px;
            border-radius: 12px;
            background-color: #1B4332;
            color: #D8F3DC;
            text-align: center;
            font-size: 20px;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)

st.title("💼 Salary Prediction App")
st.markdown("### Predict your salary based on years of experience using a **Simple Linear Regression Model**.")


years_experience = st.number_input("📅 Enter Years of Experience:", min_value=0.0, max_value=50.0, value=1.0, step=0.5)


if st.button("🔮 Predict Salary"):
    experience_input = np.array([[years_experience]])
    prediction = model.predict(experience_input)
    
    st.markdown(f"<div class='prediction-box'>💰 The predicted salary for {years_experience:.1f} years of experience is: <br><br> **${prediction[0]:,.2f}**</div>", unsafe_allow_html=True)


st.markdown("---")
st.markdown("📊 *This model was trained using a dataset of salaries and years of experience.*")
