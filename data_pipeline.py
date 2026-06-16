import pandas as pd

print("Initiating Digital Twin Pipeline...")
try:
  cad_baseline = pd.read_csv('structural_baseline.csv')
  total_mass_kg = cad_baseline['Mass_kg'].iloc[0]  # .values[0] converts into numpy array
  print(f"SUCCESS: Physical Anchor Loaded. Asset Mass: {total_mass_kg} kg")
except FileNotFoundError:
  print("ERROR: 'structural_baseline.csv' not found. Check your folder path.")
  exit()

# NASA C-MAPSS Dataset
# Simulating high-frequency vibration acceleration data (m/s^2)

mock_sensor_data = {
  'Timestamp': pd.date_range(start='2026-06-16', periods=5, freq='s'),
  'Vibration_Accel_m_s2': [4.2, 5.1, 12.4, 26.8, 3.9]
}

df_telemetry = pd.DataFrame(mock_sensor_data)

# Calculate real dynamic force
# applying newton's second law to map abstract data to your nx clamp

df_telemetry['Dynamic_Force_N'] = df_telemetry['Vibration_Accel_m_s2'] * total_mass_kg

print("\n total mass in kg \n", total_mass_kg)
print("\n Initial Sensor Log Evaluation:")
print(df_telemetry)