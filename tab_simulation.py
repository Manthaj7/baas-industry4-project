# FILE: tab_simulation.py
import streamlit as st
import plotly.graph_objects as go

def render():
    st.markdown("### 🤖 Controller Logic Simulator")
    st.markdown("Test the **Industry 4.0 Logic** by adjusting live variables manually.")
    
    col_input, col_result = st.columns([1, 1])
    
    with col_input:
        st.markdown("#### 🎛️ Simulation Inputs")
        sim_temp = st.slider("Incoming Battery Temp (°C)", 20, 60, 35)
        sim_res = st.slider("Internal Resistance (mOhm)", 20, 80, 25)
        sim_grid = st.slider("Current Grid Price (₹/kWh)", 5.0, 15.0, 7.5)
        sim_soc = st.slider("State of Charge (%)", 0, 100, 15)
        
    with col_result:
        st.markdown("#### 🧠 AI Decision Output")
        
        final_decision = "Standard Charge"
        color = "blue"
        explanation = "Normal parameters. Standard charging profile."
        
        if sim_temp > 45 or sim_res > 55:
            final_decision = "🛑 SAFETY STOP (Cool-Down)"
            color = "red"
            explanation = "Thermal Runaway Risk Detected. Charging Suspended."
        elif sim_grid > 10.0 and sim_soc > 10:
            final_decision = "📉 ECO-DELAY (Grid Load Shed)"
            color = "orange"
            explanation = "Grid Price is Peak. Delaying charge to save costs."
        elif sim_soc < 8:
            final_decision = "⚡ PRIORITY FAST CHARGE"
            color = "green"
            explanation = "Critical SOC. Fast charging authorized."
            
        st.info(f"**Decision:** {final_decision}")
        st.caption(f"**Reasoning:** {explanation}")
        
        fig_gauge = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = sim_temp,
            title = {'text': "Thermal Risk"},
            gauge = {'axis': {'range': [None, 60]},
                     'bar': {'color': color},
                     'steps': [
                         {'range': [0, 40], 'color': "lightgray"},
                         {'range': [40, 60], 'color': "gray"}],
                     'threshold': {'line': {'color': "red", 'width': 4}, 'thickness': 0.75, 'value': 45}}))
        fig_gauge.update_layout(height=250, margin=dict(l=20, r=20, t=0, b=0))
        st.plotly_chart(fig_gauge, use_container_width=True)