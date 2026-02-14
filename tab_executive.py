# FILE: tab_executive.py
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px

def render(df):
    st.markdown("### 📈 Network Performance & ROI Dashboard")
    
    # Key Metrics Calculation
    total_rev = df['Revenue'].sum()
    safety_stops = df[df['AI_Decision'].str.contains("SAFETY")].shape[0]
    grid_savings_kwh = df[df['AI_Decision'].str.contains("ECO-DELAY")].shape[0] * 1.5 
    avg_health = 100 - (df['Resistance_mOhm'].mean() - 20) 
    
    # KPI Row
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("💰 Total Revenue", f"₹{total_rev:,.0f}", "On Target")
    c2.metric("🛑 Safety Interventions", f"{safety_stops}", "Batteries Saved", delta_color="inverse")
    c3.metric("📉 Grid Load Shifted", f"{grid_savings_kwh:,.0f} kWh", "Peak Avoidance")
    c4.metric("🔋 Fleet Health Score", f"{avg_health:.1f}/100", "-0.5% vs LW")
    
    st.divider()
    
    col_chart, col_pie = st.columns([2, 1])
    
    with col_chart:
        st.markdown("**Hourly Revenue vs. Grid Cost**")
        hourly = df.groupby(df['Timestamp'].dt.hour)[['Revenue', 'Op_Cost']].mean().reset_index()
        fig_fin = go.Figure()
        fig_fin.add_trace(go.Scatter(x=hourly['Timestamp'], y=hourly['Revenue'], name='Revenue (₹)', fill='tozeroy', line=dict(color='#00CC96')))
        fig_fin.add_trace(go.Scatter(x=hourly['Timestamp'], y=hourly['Op_Cost'], name='Energy Cost (₹)', line=dict(color='#EF553B')))
        fig_fin.update_layout(template="plotly_dark", height=350, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_fin, use_container_width=True)
        
    with col_pie:
        st.markdown("**AI Decision Distribution**")
        # FIXED: Changed 'px.donut' (which doesn't exist) to 'px.pie' with hole=0.5
        fig_pie = px.pie(df, names='AI_Decision', hole=0.5, color_discrete_sequence=px.colors.sequential.RdBu)
        fig_pie.update_layout(showlegend=False, height=350, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_pie, use_container_width=True)