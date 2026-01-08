import streamlit as st
import requests

st.title("CKD Prediction")

# Collect input from user
age = st.number_input("Age", min_value=0, max_value=120, value=45)
bp = st.number_input("Blood Pressure", min_value=0, max_value=200, value=80)
sg = st.number_input("Specific Gravity", value=1.02)
al = st.number_input("Albumin", min_value=0, max_value=5, value=1)
su = st.number_input("Sugar", min_value=0, max_value=5, value=0)
rbc = st.selectbox("Red Blood Cells", ["normal", "abnormal"])
pc = st.selectbox("Pus Cell", ["normal", "abnormal"])
pcc = st.selectbox("Pus Cell Clumps", ["present", "notpresent"])
ba = st.selectbox("Bacteria", ["present", "notpresent"])
bgr = st.number_input("Blood Glucose Random", min_value=0, max_value=500, value=121)
bu = st.number_input("Blood Urea", min_value=0, max_value=200, value=36)
sc = st.number_input("Serum Creatinine", min_value=0.0, max_value=50.0, value=1.8)
sod = st.number_input("Sodium", min_value=0, max_value=200, value=138)
pot = st.number_input("Potassium", min_value=0.0, max_value=20.0, value=4.5)
hemo = st.number_input("Hemoglobin", min_value=0.0, max_value=30.0, value=11.2)
pcv = st.text_input("Packed Cell Volume", "44")
wc = st.text_input("White Blood Cell Count", "7800")
rc = st.text_input("Red Blood Cell Count", "5.2")
htn = st.selectbox("Hypertension", ["yes", "no"])
dm = st.selectbox("Diabetes Mellitus", ["yes", "no"])
cad = st.selectbox("Coronary Artery Disease", ["yes", "no"])
appet = st.selectbox("Appetite", ["good", "poor"])
pe = st.selectbox("Pedal Edema", ["yes", "no"])
ane = st.selectbox("Anemia", ["yes", "no"])

# Submit button
if st.button("Predict CKD"):
    # Prepare JSON payload
    data = {
        "age": age, "bp": bp, "sg": sg, "al": al, "su": su, "rbc": rbc,
        "pc": pc, "pcc": pcc, "ba": ba, "bgr": bgr, "bu": bu, "sc": sc,
        "sod": sod, "pot": pot, "hemo": hemo, "pcv": pcv, "wc": wc, "rc": rc,
        "htn": htn, "dm": dm, "cad": cad, "appet": appet, "pe": pe, "ane": ane
    }

    # Call Flask API
    url = "http://127.0.0.1:5001/predict"  # make sure Flask is running
    response = requests.post(url, json=data)
    
    if response.status_code == 200:
        result = response.json()
        ckd_status = "CKD Present" if result["prediction"] == 1 else "CKD Not Present"
        st.success(f"Prediction: {ckd_status}")
        st.info(f"Probability of CKD: {result['ckd_probability']}")
    else:
        st.error(f"Error: {response.text}")
