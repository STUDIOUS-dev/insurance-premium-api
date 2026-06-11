import streamlit as st
from schema.user_input import UserInput
from model.predict import predict_output

st.set_page_config(page_title="Insurance Premium Predictor")
st.title("Insurance Premium Prediction")

age = st.number_input("Age", min_value=1, max_value=120, value=30)
weight = st.number_input("Weight (kg)", min_value=1.0, value=70.0, format="%.1f")
height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.7, format="%.2f")
income_lpa = st.number_input("Income (LPA)", min_value=0.0, value=5.0, format="%.2f")
smoker = st.checkbox("Smoker")
city = st.text_input("City", value="Mumbai")
occupation = st.selectbox("Occupation", [
    'retired', 'freelancer', 'student', 'government_job',
    'business_owner', 'unemployed', 'private_job'
])

if st.button("Predict"):
    try:
        ui = UserInput(
            age=int(age), weight=float(weight), height=float(height),
            income_lpa=float(income_lpa), smoker=bool(smoker), city=city, occupation=occupation
        )

        user_input = {
            'bmi': ui.bmi,
            'age_group': ui.age_group,
            'lifestyle_risk': ui.lifestyle_risk,
            'city_tier': ui.city_tier,
            'income_lpa': ui.income_lpa,
            'occupation': ui.occupation
        }

        result = predict_output(user_input)

        st.success(f"Predicted: {result['predicted_category']} (confidence: {result['confidence']})")
        st.write(result['class_probabilities'])

    except Exception as e:
        st.error(f"Error: {e}")
