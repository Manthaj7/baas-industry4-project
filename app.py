# FILE: app.py
import streamlit as st
import pandas as pd
import data_engine  # <--- THIS IS THE KEY FIX (Import your generator)
import tab_executive
import tab_geospatial
import tab_forensic
import tab_simulation

# ==========================================
# 1. PAGE SETUP
# ==========================================
st.set_page_config(
    page_title="AI-Driven Optimized BaaS Network",
    page_icon="🔋",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for the footer and professional tab styling
st.markdown("""
<style>
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: #0E1117;
        color: #808080;
        text-align: center;
        padding: 10px;
        border-top: 1px solid #333;
        z-index: 100;
    }
    .stTabs [data-baseweb="tab-list"] { gap: 8px; }
    .stTabs [data-baseweb="tab"] {
        background-color: #0E1117; border-radius: 4px 4px 0px 0px;
        padding-top: 10px; padding-bottom: 10px; border: 1px solid #303030;
    }
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background-color: #262730; border-color: #FF4B4B;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. DATA LOADER (UPDATED TO AUTO-GENERATE)
# ==========================================
@st.cache_data
def load_data():
    # Try to load the file normally
    try:
        df = pd.read_csv('baas_simulation_data.csv')
    except FileNotFoundError:
        # IF FILE IS MISSING (Like on Streamlit Cloud), GENERATE IT INSTANTLY!
        st.warning("⚠️ Data file missing. Generating new simulation data... (Please Wait)")
        
        # Call the function from data_engine.py
        data_engine.generate_simulation_data()
        
        # Load the newly created file
        df = pd.read_csv('baas_simulation_data.csv')
        
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    return df

df = load_data()

if df is not None:
    # ==========================================
    # 3. SIDEBAR FILTERS
    # ==========================================
    with st.sidebar:
        st.header("⚙️ Network Filters")
        st.info("Industry 4.0 Controller Active")
        
        # Hour Slider
        hour_filter = st.slider("Filter by Hour", 0, 23, (0, 23))
        
        # Vehicle Type Filter
        all_types = df['Vehicle_Type'].unique()
        v_types = st.multiselect("Vehicle Fleet", all_types, default=all_types)
    
    # Apply Filters Logic
    if not v_types:
        df_filtered = df[0:0] # Show empty if nothing selected
    else:
        df_filtered = df[
            (df['Timestamp'].dt.hour >= hour_filter[0]) & 
            (df['Timestamp'].dt.hour <= hour_filter[1]) &
            (df['Vehicle_Type'].isin(v_types))
        ]

    # ==========================================
    # 4. MAIN DASHBOARD LAYOUT
    # ==========================================
    
    st.title("⚡ AI-Driven Optimized BaaS Network")
    st.markdown("### Strategic Fleet & Energy Management System")
    
    # Operational Status Line
    st.markdown(f"**Operational Node:** Bengaluru Metro Corridor | **Active Commercial Fleets:** {len(v_types)}")
    
    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Executive ROI",          
        "🗺️ Geospatial Operations",   
        "🔎 Forensic Asset Audit",    
        "🤖 AI Decision Simulator"    
    ])

    # Render Tabs via Modules
    with tab1:
        tab_executive.render(df_filtered)
    
    with tab2:
        tab_geospatial.render(df_filtered)
        
    with tab3:
        tab_forensic.render(df_filtered)
        
    with tab4:
        tab_simulation.render()

    # ==========================================
    # 5. PROFESSIONAL FOOTER
    # ==========================================
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: grey; padding-bottom: 20px;'>
            Industry 4.0 Transport Project | IIM Ranchi <br>
            <strong>Created by Manthaj Morajker</strong>
        </div>
        """, 
        unsafe_allow_html=True
    )
