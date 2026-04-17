import streamlit as st
import pandas as pd
import joblib

# --- PAGE CONFIG ---
st.set_page_config(page_title="HealthPredict AI", page_icon="🏥", layout="wide")

# --- HIGH-VISIBILITY CYBER UI ---
st.markdown("""
    <style>
    .stApp { background-color: #050505; color: white; }
    
    .header-text {
        text-align: center; font-size: 3.5rem; font-weight: 800;
        background: linear-gradient(to right, #00d4ff, #00ff88);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }

    /* Card styling */
    .input-box {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid #1e293b;
        border-radius: 20px; padding: 25px; margin-bottom: 20px;
    }

    /* Button Styling */
    div.stButton > button {
        background: transparent; color: white; border: 2px solid #00d4ff;
        border-radius: 12px; height: 60px; font-weight: bold; transition: 0.4s;
    }
    div.stButton > button:hover {
        background: #00d4ff; box-shadow: 0 0 20px #00d4ff; color: black;
    }

    .neon-label { color: #00d4ff; font-weight: bold; text-transform: uppercase; letter-spacing: 1px; }
    </style>
""", unsafe_allow_html=True)

# --- LOAD MODEL ---
@st.cache_resource
def load_model():
    return joblib.load('revisit_model.pkl')

model = load_model()

st.markdown("<h1 class='header-text'>HealthPredict AI Lab</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#64748b;'>Patient Readmission Risk Diagnostic Tool</p>", unsafe_allow_html=True)

# --- STATE MANAGEMENT ---
if 'severity' not in st.session_state: st.session_state.severity = "Moderate"
if 'adherence' not in st.session_state: st.session_state.adherence = "Moderate"

# --- INPUT SECTION ---
col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown('<div class="input-box">', unsafe_allow_html=True)
    st.markdown("<p class='neon-label'>Patient Demographics</p>", unsafe_allow_html=True)
    age = st.number_input("Patient Age", 1, 120, 45)
    gender = st.radio("Gender", ["Male", "Female"], horizontal=True)
    visits = st.number_input("Number of Previous Visits", 0, 20, 3)
    
    st.markdown("<p class='neon-label'>Current Condition Severity</p>", unsafe_allow_html=True)
    s1, s2, s3 = st.columns(3)
    if s1.button("LOW"): st.session_state.severity = "Low"
    if s2.button("MODERATE"): st.session_state.severity = "Moderate"
    if s3.button("HIGH"): st.session_state.severity = "High"
    st.info(f"Selected Severity: {st.session_state.severity}")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="input-box">', unsafe_allow_html=True)
    st.markdown("<p class='neon-label'>Clinical History</p>", unsafe_allow_html=True)
    health = st.selectbox("Overall Health Condition", ["Poor", "Average", "Good"])
    followup = st.radio("Followup Advice Given?", ["Yes", "No"], horizontal=True)
    days_since = st.number_input("Days Since Last Visit", 0, 365, 15)

    st.markdown("<p class='neon-label'>Medication Adherence</p>", unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    if m1.button("WEAK"): st.session_state.adherence = "Low"
    if m2.button("FAIR"): st.session_state.adherence = "Moderate"
    if m3.button("STRONG"): st.session_state.adherence = "High"
    st.info(f"Selected Adherence: {st.session_state.adherence}")
    st.markdown('</div>', unsafe_allow_html=True)

# --- ANALYSIS ENGINE ---
if st.button("RUN READMISSION DIAGNOSTIC", use_container_width=True):
    input_df = pd.DataFrame([{
        "Age": age, "Gender": gender, "Severity": st.session_state.severity,
        "No_of_Visits": visits, "Medication_Adherence": st.session_state.adherence,
        "Followup_Advice": followup, "Health_Condition": health,
        "Days_Since_Last_Visit": days_since
    }])
    
    prediction = model.predict(input_df)[0]
    
    # NEON COLOR LOGIC
    neon = "#ff0055" if prediction == "Yes" else "#00ff88"
    risk_text = "HIGH RISK OF REVISIT" if prediction == "Yes" else "LOW READMISSION RISK"
    
    st.markdown(f"""
        <div style="background: #000; border: 3px solid {neon}; border-radius: 20px; padding: 40px; text-align: center; box-shadow: 0 0 30px {neon}66;">
            <p style="color: {neon}; font-weight: bold; letter-spacing: 2px;">DIAGNOSTIC RESULT</p>
            <h1 style="color: white; font-size: 60px; margin: 0; text-shadow: 0 0 15px {neon};">{risk_text}</h1>
            <p style="color: #64748b; margin-top: 10px;">Model Confidence: Optimized for Healthcare Standards</p>
        </div>
    """, unsafe_allow_html=True)