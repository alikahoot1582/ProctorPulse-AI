# app.py
import streamlit as st
import pandas as pd
import numpy as np
import altair as alt
import json
import time
from datetime import datetime, timedelta
from groq import Groq

# --- STREAMLIT DASHBOARD CONFIGURATION ---
st.set_page_config(
    page_title="ProctorPulse AI 🛡️",
    page_icon="👀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- DIRECT COGNITIVE API PROVISIONING ---
# Directly entering the API key as requested. Replace the placeholder string with your real Groq credentials.
GROQ_API_KEY = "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"

@st.cache_resource
def get_groq_client():
    if not GROQ_API_KEY or GROQ_API_KEY == "YOUR_GROQ_API_KEY_HERE":
        st.warning("⚠️ Critical Notice: Please hardcode your functional Groq API key directly into the app.py variable space.")
    return Groq(api_key=GROQ_API_KEY)

client = get_groq_client()
# Best-of-breed high-throughput model hosted on Groq LPU Architecture
TARGET_MODEL = "openai/gpt-oss-120b"

# --- CORE IN-MEMORY DATA STORAGE AND SIMULATION STATE ---
if "telemetry_log" not in st.session_state:
    # Hydrate with realistic historical baseline metrics for pristine Altair distribution plots
    np.random.seed(42)
    base_time = datetime.now() - timedelta(hours=2)
    
    mock_data = []
    anomaly_types = ["👀 Gaze Deviation", "📱 Prohibited Device", "👤 Secondary Individual", "🔇 Audio Threshold Breach"]
    severities = ["Low", "Medium", "High", "Critical"]
    
    for i in range(40):
        timestamp = base_time + timedelta(minutes=i * 3)
        risk_score = float(np.clip(np.random.normal(35, 15), 10, 95))
        # High risk scores map to serious violations
        if risk_score > 65:
            v_type = np.random.choice(anomaly_types[1:])
            severity = np.random.choice(severities[2:])
        else:
            v_type = anomaly_types[0] if risk_score > 40 else "Clear"
            severity = np.random.choice(severities[:2]) if v_type != "Clear" else "None"
            
        mock_data.append({
            "Timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            "Candidate_ID": f"CAN-{np.random.randint(1001, 1020)}",
            "Telemetry_Risk_Index": risk_score,
            "Flagged_Anomaly": v_type,
            "Severity_Tier": severity,
            "Assessment_Unit": np.random.choice(["Advanced Mathematics", "Neural Network Dynamics", "Quantum Computing"])
        })
    st.session_state.telemetry_log = mock_data

if "student_flags" not in st.session_state:
    st.session_state.student_flags = []

# --- MULTI-VIEWPORT ROUTING CONTROLLER ---
st.sidebar.markdown("# 🛡️ ProctorPulse Engine")
st.sidebar.markdown("### Behavioral Context Agent Platform")
view_mode = st.sidebar.radio(
    "Select System Viewport Panel:",
    ["📝 Candidate Examination Portal", "📊 Supervisor Analytics Workspace"]
)

st.sidebar.markdown("---")
st.sidebar.caption(f"🚀 Powered by Groq Core\nEngine Framework Target:\n{TARGET_MODEL}")

# ==========================================
# PORTAL 1: CANDIDATE EXAMINATION INTERFACE
# ==========================================
if view_mode == "📝 Candidate Examination Portal":
    st.title("📝 ProctorPulse Secure Assessment Workspace")
    st.subheader("Active Session Environment: Integrity Verification Online 👀")
    
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.info("💡 **Integrity Protocol Active:** Eye movements, environmental audio levels, and peripheral frames are subject to continuous computational monitoring.")
        
        with st.form("exam_form_terminal"):
            st.markdown("### Section A: Algorithmic Systems Verification")
            st.markdown("**Question 1:** Contrast the conceptual scaling limitations of hardware-level GPU compute arrays vs. deterministic LPU (Language Processing Unit) architectures for ultra-low latency token generation.")
            response_1 = st.text_area("Candidate Execution Workspace", placeholder="Type technical proof here...")
            
            st.markdown("**Question 2:** Explain how deep learning models face architectural degradation when exposed to sequence vectors exceeding their native attention windows.")
            response_2 = st.text_area("Mathematical Analysis Fields", placeholder="Enter structural context...")
            
            submit_exam = st.form_submit_button("Lock & Package Examination Transcript")
            if submit_exam:
                st.success("🔒 Submission Package Sealed. Assessment transmitted successfully to the administrative ledger.")

    with col_right:
        st.markdown("### 👀 Environment Tracking Feed")
        
        # Interactive UI Buttons to simulate student behavior telemetry events
        st.caption("Interact with the operational controls below to inject simulated sensory violations into the telemetry logging framework:")
        
        c1, c2 = st.columns(2)
        with c1:
            gaze_trigger = st.button("👁️ Deflect Eye Gaze")
            phone_trigger = st.button("📱 Draw Smartphone")
        with c2:
            multi_trigger = st.button("👥 Detect Room Guest")
            clear_trigger = st.button("🟢 Maintain Perfect Focus")
            
        triggered_anomaly = None
        if gaze_trigger: triggered_anomaly = ("👀 Gaze Deviation", 45.0, "Medium")
        if phone_trigger: triggered_anomaly = ("📱 Prohibited Device", 88.5, "High")
        if multi_trigger: triggered_anomaly = ("👤 Secondary Individual", 94.2, "Critical")
        if clear_trigger: triggered_anomaly = ("Clear", 12.4, "None")
        
        # Run live frame evaluation through Groq API Client 
        if triggered_anomaly:
            anomaly_name, anomaly_score, anomaly_severity = triggered_anomaly
            current_time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Construct a comprehensive analytical system prompt for the Groq 120B Model
            system_prompt = (
                "You are the advanced behavioral parsing engine within ProctorPulse software. "
                "You review numerical telemetry logs generated by edge-based computer vision layers, "
                "contextualize raw data anomalies into concise, professional sentences, and "
                "output structural risk reports with a sharp, formal tone."
            )
            
            user_input = f"Generate a behavioral audit note for: Anomaly={anomaly_name}, RiskScore={anomaly_score}, Severity={anomaly_severity}."
            
            with st.spinner("Processing biometric frame telemetry via Groq LPU..."):
                try:
                    chat_completion = client.chat.completions.create(
                        messages=[
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_input}
                        ],
                        model=TARGET_MODEL,
                        temperature=0.1,
                        max_tokens=150
                    )
                    ai_analysis_report = chat_completion.choices[0].message.content
                except Exception as e:
                    ai_analysis_report = f"Fallback Engine Warning: Log generated successfully. Protocol encountered execution error during live API sync: {str(e)}"
            
            # Append newly generated contextual anomaly data package to persistence list
            new_log = {
                "Timestamp": current_time_str,
                "Candidate_ID": "CAN-5421", # Active user placeholder
                "Telemetry_Risk_Index": anomaly_score,
                "Flagged_Anomaly": anomaly_name,
                "Severity_Tier": anomaly_severity,
                "Assessment_Unit": "Neural Network Dynamics"
            }
            st.session_state.telemetry_log.append(new_log)
            
            # Render UI feedback for candidate tracking logs
            if anomaly_name != "Clear":
                st.error(f"**Integrity Warning:** Automated alert logged: {anomaly_name}")
                st.caption(f"**AI Contextual Diagnosis:** {ai_analysis_report}")
            else:
                st.success("🟢 Ambient visual vector verified as within standard parameters.")

# ==========================================
# PORTAL 2: SUPERVISOR ANALYTICS WORKSPACE
# ==========================================
elif view_mode == "📊 Supervisor Analytics Workspace":
    st.title("📊 Multi-Agent Supervisor Control Operations Room")
    st.subheader("Global Integrity Telemetry Data Visualizations 👀")
    
    # Process session memory to standard Pandas DataFrame format
    df_logs = pd.DataFrame(st.session_state.telemetry_log)
    df_logs["Timestamp"] = pd.to_datetime(df_logs["Timestamp"])
    
    # Render upper summary analytics cards
    total_scans = len(df_logs)
    active_anomalies = len(df_logs[df_logs["Flagged_Anomaly"] != "Clear"])
    critical_escalations = len(df_logs[df_logs["Severity_Tier"].isin(["High", "Critical"])])
    
    m1, m2, m3 = st.columns(3)
    with m1: st.metric("Telemetry Event Logs Processed", total_scans)
    with m2: st.metric("Active Flagged Integrity Breaches", active_anomalies, delta_color="inverse")
    with m3: st.metric("High/Critical Incident Escalations", critical_escalations)
    
    st.markdown("---")
    st.subheader("📈 Altair Analytical Data Explorations")
    
    vis_col1, vis_col2 = st.columns(2)
    
    with vis_col1:
        st.markdown("#### Real-time Risk Variance Timeline")
        # CHART 1: Accurate Time-Series Line Graph with interactive point tooltips
        time_chart = alt.Chart(df_logs).mark_line(point=True, color='#e74c3c').encode(
            x=alt.X('Timestamp:T', title='Timeline Grid (HH:MM:SS)'),
            y=alt.Y('Telemetry_Risk_Index:Q', title='Calculated Risk Index (%)', scale=alt.Scale(domain=[0, 100])),
            tooltip=['Timestamp:T', 'Candidate_ID:N', 'Telemetry_Risk_Index:Q', 'Flagged_Anomaly:N', 'Severity_Tier:N']
        ).properties(height=350).interactive()
        
        st.altair_chart(time_chart, use_container_width=True)
        
    with vis_col2:
        st.markdown("#### Violation Density Distribution by Severity")
        # CHART 2: Accurate Grouped Bar Chart isolating systemic vulnerability profiles
        filtered_anomalies_df = df_logs[df_logs["Flagged_Anomaly"] != "Clear"]
        
        density_chart = alt.Chart(filtered_anomalies_df).mark_bar().encode(
            x=alt.X('Flagged_Anomaly:N', title='Categorized Anomaly Type', axis=alt.Axis(labelAngle=-15)),
            y=alt.Y('count():Q', title='Aggregated Incident Occurrence'),
            color=alt.Color('Severity_Tier:N', title='Risk Class Profile', scale=alt.Scale(
                domain=['Low', 'Medium', 'High', 'Critical'],
                range=['#3498db', '#f1c40f', '#e67e22', '#9b59b6']
            )),
            tooltip=['Flagged_Anomaly:N', 'count():Q', 'Severity_Tier:N']
        ).properties(height=350)
        
        st.altair_chart(density_chart, use_container_width=True)
        
    st.markdown("---")
    st.markdown("#### 📑 Historic Operational System Audit Ledger")
    # Show clean searchable data grid sorted by descending timeline order
    st.dataframe(
        df_logs.sort_values(by="Timestamp", ascending=False),
        use_container_width=True,
        hide_index=True
    )
