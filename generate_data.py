# FILE: generate_data.py
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# CONFIGURATION
NUM_ROWS = 12500
START_DATE = datetime(2026, 3, 1)
STATIONS = [
    'BLR-IND-01', 'BLR-KOR-02', 'BLR-HSR-03', 'BLR-WFD-04', 'BLR-JPN-05',
    'BLR-ELE-06', 'BLR-MAL-07', 'BLR-MGR-08', 'BLR-YEL-09', 'BLR-BAN-10'
]
VEHICLE_TYPES = ['2W-Scooter', '2W-Performance', '3W-Cargo']
RIDERS = [f'RIDER-{i:04d}' for i in range(1000, 1500)]
BATTERIES = [f'BAT-{i:04d}' for i in range(5000, 5800)]
BASE_RESISTANCE = 25 

def generate_baas_data():
    data = []
    current_time = START_DATE
    print("Generating simulation data... this may take a moment.")

    for i in range(NUM_ROWS):
        current_time += timedelta(minutes=random.randint(1, 4))
        hour = current_time.hour
        
        # Environmental Context (Bengaluru)
        base_temp = 24 + (10 * np.sin((hour - 4) * np.pi / 12)) 
        ambient_temp = round(base_temp + random.uniform(-1, 2), 1)
        
        station = random.choice(STATIONS)
        vehicle = random.choices(VEHICLE_TYPES, weights=[0.6, 0.1, 0.3])[0]
        rider = random.choice(RIDERS)
        battery = random.choice(BATTERIES)
        
        # Battery Health Forensics
        cycle_count = random.randint(100, 1500) 
        internal_resistance = round(BASE_RESISTANCE + (cycle_count * 0.015) + random.uniform(0, 5), 2)
        soh_current = max(0, 100 - ((internal_resistance - BASE_RESISTANCE) * 1.5))
        
        # Incoming State
        soc_in = random.randint(5, 25)
        usage_heat = 15 if vehicle == '3W-Cargo' else 8
        if vehicle == '2W-Performance': usage_heat += 5
        temp_in = round(ambient_temp + usage_heat + random.uniform(-2, 5), 1)
        
        # Grid & Demand
        is_peak = (9 <= hour <= 11) or (18 <= hour <= 21)
        queue_length = random.randint(3, 12) if is_peak else random.randint(0, 2)
        energy_price_inr = 11.50 if is_peak else 7.20 
        
        # AI Agent Logic
        ai_decision = "Standard_Charge"
        charging_speed_kw = 3.5
        
        if temp_in > 42 or internal_resistance > 45:
            if queue_length > 8:
                ai_decision = "Force_Charge_Critical" # High Demand Override
                charging_speed_kw = 7.0
            else:
                ai_decision = "Smart_Cool_Down" # Self-Healing
                charging_speed_kw = 0.0
        elif is_peak and soc_in < 10:
             ai_decision = "Fast_Charge_Peak"
             charging_speed_kw = 6.0
        else:
             ai_decision = "Eco_Trickle_Charge"
             charging_speed_kw = 1.5

        # Outcomes
        energy_consumed = (100 - soc_in) * 0.02 
        cost_to_provider = round(energy_consumed * energy_price_inr, 2)
        revenue_from_rider = 60 
        value_protected_inr = 50 if ai_decision == "Smart_Cool_Down" else 0
        
        data.append([
            current_time, station, battery, rider, vehicle, 
            soc_in, temp_in, ambient_temp, 
            cycle_count, internal_resistance, soh_current,
            queue_length, energy_price_inr, 
            ai_decision, charging_speed_kw, 
            cost_to_provider, revenue_from_rider, value_protected_inr
        ])

    columns = [
        'Timestamp', 'Station_ID', 'Battery_ID', 'Rider_ID', 'Vehicle_Type',
        'SoC_In_Percent', 'Temp_In_Celsius', 'Ambient_Temp_Celsius',
        'Cycle_Count', 'Internal_Resistance_mOhm', 'SoH_Current_Percent',
        'Queue_Length', 'Grid_Price_INR_per_kWh',
        'AI_Action_Taken', 'Charging_Rate_kW',
        'Op_Cost_INR', 'Revenue_INR', 'Value_Protected_INR'
    ]
    
    df = pd.DataFrame(data, columns=columns)
    df.to_csv('baas_network_forensic_data.csv', index=False)
    print("Data Generated Successfully!")

if __name__ == "__main__":
    generate_baas_data()