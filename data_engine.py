# FILE: data_engine.py
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# CONFIGURATION
NUM_ROWS = 15000
START_DATE = datetime(2026, 3, 1)

# REAL BENGALURU COORDINATES
STATION_CONFIG = {
    'BLR-IND-01': {'name': 'Indiranagar Hub', 'lat': 12.9784, 'lon': 77.6408},
    'BLR-KOR-02': {'name': 'Koramangala Sony Signal', 'lat': 12.9352, 'lon': 77.6245},
    'BLR-HSR-03': {'name': 'HSR Layout Sec 2', 'lat': 12.9121, 'lon': 77.6446},
    'BLR-WFD-04': {'name': 'Whitefield ITPL', 'lat': 12.9698, 'lon': 77.7500},
    'BLR-JPN-05': {'name': 'JP Nagar Phase 3', 'lat': 12.9063, 'lon': 77.5857},
    'BLR-ELE-06': {'name': 'Electronic City Ph1', 'lat': 12.8452, 'lon': 77.6602},
    'BLR-MG-07':  {'name': 'MG Road Central', 'lat': 12.9756, 'lon': 77.6066},
    'BLR-BEL-08': {'name': 'Bellandur EcoSpace', 'lat': 12.9260, 'lon': 77.6762},
    'BLR-MAR-09': {'name': 'Marathahalli Bridge', 'lat': 12.9592, 'lon': 77.6974},
    'BLR-BAN-10': {'name': 'Banashankari Depot', 'lat': 12.9255, 'lon': 77.5468}
}

VEHICLE_TYPES = ['3W-Cargo (Logistics)', '2W-Scooter (Delivery)', '2W-Bike (Taxi)']

def generate_simulation_data():
    data = []
    current_time = START_DATE
    station_ids = list(STATION_CONFIG.keys())
    
    print("🚀 Generating Professional Telemetry Data...")

    for i in range(NUM_ROWS):
        current_time += timedelta(seconds=random.randint(45, 120))
        hour = current_time.hour
        s_id = random.choice(station_ids)
        s_meta = STATION_CONFIG[s_id]
        
        base_temp = 24 + (11 * np.sin((hour - 5) * np.pi / 12)) 
        ambient_temp = round(base_temp + random.uniform(-1.5, 1.5), 1)
        
        is_peak = (8 <= hour <= 11) or (18 <= hour <= 21)
        grid_price = round(random.uniform(10.5, 12.5), 2) if is_peak else round(random.uniform(6.0, 7.5), 2)
        
        cycle_count = random.randint(50, 2000)
        base_r = 22 + (cycle_count * 0.012)
        abuse_factor = random.choice([0, 0, 0, 5, 15]) 
        internal_resistance = round(base_r + abuse_factor + random.uniform(0, 2), 2)
        
        soc_in = random.randint(2, 30)
        vehicle = random.choices(VEHICLE_TYPES, weights=[0.4, 0.5, 0.1])[0]
        heat_load = 18 if 'Cargo' in vehicle else 10
        temp_in = round(ambient_temp + heat_load + random.uniform(-2, 6), 1)
        
        # AI LOGIC
        decision = "Standard Charge"
        charge_rate_kw = 3.3
        intervention_msg = "Normal Operation"
        
        if temp_in > 45 or internal_resistance > 55:
            decision = "🛑 SAFETY STOP (Cool-Down)"
            charge_rate_kw = 0.0
            intervention_msg = "Thermal Runaway Prevention Triggered"
        elif is_peak and soc_in > 10:
            decision = "📉 ECO-DELAY (Grid Load Shed)"
            charge_rate_kw = 1.1
            intervention_msg = f"Peak Grid Price (₹{grid_price}) - Charging Slowed"
        elif soc_in < 8 and not is_peak:
            decision = "⚡ PRIORITY FAST CHARGE"
            charge_rate_kw = 6.6
            intervention_msg = "Critical SOC - Rider Priority"
            
        energy_used = (100 - soc_in) * 0.025 
        cost = round(energy_used * grid_price, 2)
        revenue = round(40 + (energy_used * 15), 2) 
        
        data.append([
            current_time, s_id, s_meta['name'], s_meta['lat'], s_meta['lon'],
            vehicle, soc_in, temp_in, ambient_temp,
            cycle_count, internal_resistance,
            grid_price, decision, charge_rate_kw,
            cost, revenue, intervention_msg
        ])

    cols = [
        'Timestamp', 'Station_ID', 'Station_Name', 'Lat', 'Lon',
        'Vehicle_Type', 'SOC_In', 'Temp_In', 'Ambient_Temp',
        'Cycle_Count', 'Resistance_mOhm',
        'Grid_Price', 'AI_Decision', 'Charge_Rate_kW',
        'Op_Cost', 'Revenue', 'Intervention_Log'
    ]
    
    pd.DataFrame(data, columns=cols).to_csv('baas_simulation_data.csv', index=False)
    print("✅ Data Generated Successfully.")

if __name__ == "__main__":
    generate_simulation_data()