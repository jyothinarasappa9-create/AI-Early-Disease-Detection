import streamlit as st

st.set_page_config(
    page_title="AI Early Disease Detection",
    page_icon="🩺"
)

st.title("🩺 AI Early Disease Detection")

st.write("Early health risk screening prototype.")

st.warning(
    "This is an educational prototype, "
    "not a medical diagnosis."
)

st.header("Enter Your Health Details")

age = st.number_input(
    "Age", 1, 120, 25
)

glucose = st.number_input(
    "Blood glucose (mg/dL)", 0, 600, 100
)

bmi = st.number_input(
    "BMI", 5.0, 80.0, 22.0
)

blood_pressure = st.number_input(
    "Systolic blood pressure", 0, 300, 120
)

if st.button("Analyze My Health"):
    st.subheader("Health Summary")

    st.write("Age:", age)
    st.write("Glucose:", glucose, "mg/dL")
    st.write("BMI:", bmi)
    st.write("Blood pressure:", blood_pressure)

    st.success("Information received successfully!")

    st.info(
        "This prototype does not yet have a trained AI model. "
        "Consult a doctor for medical interpretation."
    )
