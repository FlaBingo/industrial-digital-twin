# Manufacturing Digital Twin: Physics-Informed Predictive Maintenance Pipeline

This repository contains an end-to-end Industrial IoT (IIoT) analytics pipeline that demonstrates how to bridge physical mechanical design parameters with cloud-scale time-series sensor telemetry. 

By integrating deterministic geometric metrics extracted from a **Siemens NX 3D CAD Assembly** with high-frequency multivariate sensor streams (**NASA C-MAPSS dataset**), this digital twin maps abstract acceleration anomalies to actual operational forces ($F = m \cdot a$) to predict fatigue thresholds and prevent production line downtime.

---

## 🛠️ The Core Technical Thesis
Standard data analytics frameworks process telemetry in isolation, missing crucial physical context. This project implements a **Physics-Informed Data Architecture**:
1. **Physical Constraint Anchor:** Extracts geometric invariants (Mass, Volume, Center of Gravity, Inertia Matrices) directly from industrial fixture CAD data (Pneumatic Toggle Clamp).
2. **Telemetry Ingestion:** Streamlines 21 channels of operational environmental data (Vibration, Thermal Friction, Pressure Fluctuations).
3. **Feature Engineering Engine:** Merges real-world mass metrics with raw telemetry variables to calculate structural loads dynamically rather than relying purely on statistical approximations.

---

## 📈 System Architecture & Data Flow
```
+-----------------------------------+
|   Siemens NX 3D CAD Assembly      | -> Mass: 2.0657 kg
|   (Physical Inertial Constants)   | -> Volume: 263,793 mm³
+-----------------------------------+
     |
     v (Ingested as structural_baseline.csv)
+-----------------------------------+
|   Python / Pandas Processing      | <--- Ingests NASA C-MAPSS
|   (Physics-Informed Computing)    |      Multivariate Sensor Logs
+-----------------------------------+
     |
     v (F = M * A Transformation Engine)
+--------------------------------------+
| Analytics Dashboard / FastAPI Target | -> Real-time Fatigue Tracking
|   (Predictive Failure Thresholds)    | -> Structural Load Limits
+--------------------------------------+
```

---

## 📊 Dataset & Structural Baselines

### 1. CAD Geometry Constraints (Siemens NX Output)
The analytical pipeline anchor relies on the physical attributes derived from an industrial pneumatic toggle clamp assembly:
* **Total Component Mass ($M$):** `2.0657 kg`
* **Total Volumetric Envelope ($V$):** `263793.2749 mm³`
* **Surface Area ($A$):** `102965.4169 mm²`
* **Center of Mass Coordinates:** `Point(111.8747, -2.1594, -0.0125) mm`

### 2. Operational Telemetry Source (NASA C-MAPSS)
* **Dataset Engine Simulation Logs:** Multivariate time-series data mapping deterioration cycles.
* **Mended Variables:** High-frequency vibration parameters mapped directly to fixture-base acceleration vectors.

---

## 💻 Repository Directory Structure

```text
├── data/
│   ├── structural_baseline.csv   # Deterministic physical constraints from CAD
│   ├── train_FD001.txt           # NASA C-MAPSS operational training sets
│   └── test_FD001.txt            # Operational test logs
├── data_pipeline.py              # Ingestion engine & data processing backend
└── requirements.txt              # Environment dependencies
```

## 🚀 Quick Start & Installation
### Prerequisites
Ensure you have Python 3.10+ installed on your workspace environment.

1. Clone the Workspace
```Bash
git clone https://github.com/FlaBingo/industrial-digital-twin.git
```

2. Configure Dependencies
```Bash
pip install pandas numpy
```
3. Run the Processing Engine
```Bash
python data_pipeline.py
```