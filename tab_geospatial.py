# FILE: tab_geospatial.py
import streamlit as st
import plotly.express as px

def render(df):
    st.markdown("### 🗺️ Live Station Status (Bengaluru Corridor)")
    
    # Aggregate data by station for the map
    map_data = df.groupby(['Station_Name', 'Lat', 'Lon']).agg({
        'Temp_In': 'mean',
        'Revenue': 'sum',
        'AI_Decision': 'count'
    }).reset_index()
    
    map_data.rename(columns={'AI_Decision': 'Traffic_Volume'}, inplace=True)
    
    # MAP VISUALIZATION
    # We use 'open-street-map' for a colorful, detailed street view without needing a token.
    fig_map = px.scatter_mapbox(
        map_data, 
        lat="Lat", 
        lon="Lon", 
        color="Temp_In",
        size="Traffic_Volume",
        hover_name="Station_Name",
        hover_data={"Revenue": ":.0f"},
        color_continuous_scale="RdYlGn_r", # Red is hot (bad), Green is cool (good)
        zoom=10, 
        height=600,
        title="Station Heatmap (Color=Avg Temp, Size=Traffic)"
    )
    
    # UPDATED: Changed style to 'open-street-map' for colorful view
    fig_map.update_layout(mapbox_style="open-street-map")
    fig_map.update_layout(margin={"r":0,"t":40,"l":0,"b":0})
    
    st.plotly_chart(fig_map, use_container_width=True)