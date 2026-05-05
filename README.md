# 🏭 Industrial Energy Optimization System (Steel Industry)

## 📌 Overview

This project presents an end-to-end industrial analytics solution designed to optimize energy consumption in a steel manufacturing environment.

The system analyzes operational data, predicts expected energy usage, detects inefficiencies, and generates actionable recommendations to reduce cost and improve efficiency.

---

## 🎯 Business Objective

The goal of this project is to:

* Analyze industrial energy consumption patterns
* Predict expected energy usage
* Identify inefficiencies and abnormal consumption
* Provide data-driven optimization recommendations

This project simulates a real-world use case for industrial companies operating in energy-intensive sectors (e.g. metallurgy, energy, manufacturing).

---

## 🚀 Key Features

* 📊 Exploratory Data Analysis (EDA) with business insights
* 🔮 Energy consumption prediction using ML models
* ⚙️ Optimization layer for inefficiency detection
* 💰 Cost impact estimation
* 📌 Rule-based recommendation engine

---

## 📊 Executive Summary

The analysis reveals several key findings:

* Energy consumption follows clear daily patterns with peak periods:

  * Morning (09:00–11:00)
  * Afternoon (14:00–16:00)

* Afternoon shift shows the highest consumption, while night shift exhibits the highest inefficiency.

* Energy usage is strongly driven by operational load, but efficiency varies significantly.

* Reactive power and power factor issues are major contributors to inefficiency.

* The system identified:

  * ~28,547 kWh excess energy consumption
  * ~€3,426 excess cost
  * 1,547 inefficient cases

### 💡 Key Insight

The main driver of excess cost is **operational inefficiency (production scheduling)** rather than purely technical limitations.

---

## 🏗️ Project Architecture

```text
Raw Data
   ↓
Preprocessing & Feature Engineering
   ↓
EDA (Business Insights)
   ↓
Modeling (Prediction Engine)
   ↓
Optimization Layer (Decision Engine)
   ↓
Recommendations & Cost Impact
```

---

## 🧠 Machine Learning Models

| Model         | MAE  | RMSE |
| ------------- | ---- | ---- |
| Baseline      | 28.8 | 33.7 |
| Random Forest | 7.93 | 14.8 |
| XGBoost       | 7.92 | 14.7 |

### 📌 Insight

* ~70–75% improvement over baseline
* Energy consumption is highly predictable
* Model can act as an **Expected Consumption Benchmark**

---

## ⚙️ Optimization Layer

The system compares:

```text
Actual Consumption vs Predicted Consumption
```

and identifies:

* Excess energy usage
* Cost impact
* Root cause of inefficiency
* Recommended action

---

## 💰 Optimization Results

* Total Excess Energy: **~28,547 kWh**
* Total Excess Cost: **~€3,426**
* Excess Cases: **1,547**

### 🔎 Key Finding

Inefficiencies are **localized (operational)** rather than systemic.

---

## 📌 Top Optimization Drivers

| Recommendation                     | Cost Impact (€) |
| ---------------------------------- | --------------- |
| Production Scheduling Optimization | ~1,954          |
| Reactive Power Loss Reduction      | ~722            |
| Power Factor Improvement           | ~292            |
| Idle Equipment Optimization        | ~196            |

---

## 💡 Business Recommendations

### 🔹 1. Production Scheduling Optimization

* Reduce peak load concentration
* Improve load balancing

### 🔹 2. Reactive Power Management

* Reduce energy losses
* Improve electrical efficiency

### 🔹 3. Power Factor Correction

* Avoid penalties
* Improve system stability

### 🔹 4. Idle Equipment Control

* Implement shutdown policies
* Reduce non-productive energy usage

---

## 🧰 Tech Stack

* Python
* Pandas / NumPy
* Scikit-learn
* XGBoost
* Matplotlib

---

## 📂 Project Structure

```text
industrial-energy-optimization/
│
├── data/
├── notebooks/
│   ├── 01_initial_eda.ipynb
│   └── 02_modeling.ipynb
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── modeling.py
│   ├── optimization.py
│
├── outputs/
│   ├── figures/
│   ├── csv/
│   └── reports/
│
├── requirements.txt
└── README.md
```

---

## 📈 Business Value

This project demonstrates how data-driven analytics can:

* Reduce operational energy costs
* Improve efficiency without reducing production
* Enable real-time decision-making
* Support sustainability initiatives

---

## 📊 Dashboard

The project includes an interactive Power BI dashboard for exploring:

- Energy consumption patterns
- Cost drivers
- Inefficiency detection
- Optimization opportunities

📁 File: dashboards/industrial_energy_optimization_dashboard.pbix

---

## 🚀 Future Improvements

* Real-time data integration
* Dashboard (Power BI / Streamlit)
* Time-series forecasting models
* Integration with ERP systems (e.g. Soft1)
* Advanced optimization (reinforcement learning / scheduling algorithms)

---

## 👤 Author

Konstantinos Chasiotis

Business Operations & AI/Data Transformation
Transitioning into Data & AI roles with focus on industrial analytics

---
