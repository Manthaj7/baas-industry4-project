# FILE: tab_forensic.py
import streamlit as st
import plotly.express as px

def render(df):
    st.markdown("### 🔎 Forensic Battery Analysis")
    st.info("Identifying 'rogue' batteries showing premature aging or abuse.")
    
    fig_forensic = px.scatter(
        df, 
        x="Cycle_Count", 
        y="Resistance_mOhm", 
        color="AI_Decision",
        hover_data=['Vehicle_Type', 'Station_Name'],
        title="Cycle Count vs. Internal Resistance (The Degradation Curve)",
        color_discrete_map={
            "Standard Charge": "#636EFA",
            "🛑 SAFETY STOP (Cool-Down)": "#EF553B",
            "⚡ PRIORITY FAST CHARGE": "#00CC96",
            "📉 ECO-DELAY (Grid Load Shed)": "#FFA15A"
        }
    )
    fig_forensic.add_shape(type="line", x0=0, y0=55, x1=2000, y1=55, line=dict(color="Red", width=2, dash="dash"))
    st.plotly_chart(fig_forensic, use_container_width=True)
    
    with st.expander("📂 View Detailed Audit Logs"):
        st.dataframe(df[['Timestamp', 'Station_Name', 'Vehicle_Type', 'Resistance_mOhm', 'AI_Decision', 'Intervention_Log']].sort_values(by='Timestamp', ascending=False).head(100))