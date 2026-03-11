# Electric Vehicle (EV) Analytics Platform

A comprehensive data analytics platform for Electric Vehicle charging patterns, battery performance monitoring, and model comparison. Built with Flask, SQLite, and interactive Plotly visualizations.

![EV Analytics Platform](docs/screenshot.png)

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Data Sources](#data-sources)
- [Visualizations](#visualizations)
- [API Endpoints](#api-endpoints)
- [Project Structure](#project-structure)

---

## Overview

The EV Analytics Platform demonstrates how data analytics transforms electric vehicle operations across three key scenarios:

1. **City Energy Planning** - Analyze charging patterns to ensure grid stability
2. **Fleet Management** - Monitor battery health and optimize vehicle performance
3. **Consumer Decision Making** - Compare EV models on price, range, and environmental impact

The platform includes:
- **27,500+ data points** across charging patterns, battery performance, and EV models
- **25+ interactive visualizations** using Plotly.js
- **3 comprehensive dashboards** with real-time filtering
- **5-scene interactive story** showcasing the analytics journey
- **RESTful API** for data access

---

## Features

### Scenario 1: Charging Pattern Analysis
- **Peak Hours Analysis** - Identify when EV owners charge their vehicles
- **Neighborhood Heatmaps** - Visualize geographic charging demand
- **Monthly Trends** - Track usage patterns over time
- **Station Type Distribution** - Analyze charging infrastructure usage
- **User Type Segmentation** - Compare residential, commercial, fleet, and public transport users

### Scenario 2: Battery Performance Monitoring
- **Health Trends** - Track battery degradation over time
- **Predicted vs Actual Range** - Validate range predictions
- **Driving Condition Impact** - Analyze how terrain and weather affect performance
- **Efficiency Analysis** - Monitor kWh consumption patterns
- **Maintenance Alerts** - Identify vehicles needing battery replacement

### Scenario 3: EV Model Comparison
- **Price vs Range Scatter** - Compare value across models
- **Efficiency Rankings** - Find the most energy-efficient vehicles
- **Cost Analysis** - Calculate 5-year ownership costs
- **Environmental Impact** - Compare CO2 emissions and savings
- **Personal Savings Calculator** - Estimate savings based on driving habits

---

## Architecture

```
EV Analytics Platform
├── Database Layer (SQLite)
│   ├── charging_patterns (5,000 records)
│   ├── battery_performance (6,100 records)
│   ├── ev_models (25 records)
│   └── fleet_operations (16,434 records)
├── Backend (Flask)
│   ├── RESTful API endpoints
│   ├── Data aggregation and filtering
│   └── Database connection management
└── Frontend (HTML/CSS/JS)
    ├── Bootstrap 5 responsive design
    ├── Plotly.js interactive charts
    └── Responsive dashboards
```

---

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone or Extract the Project
```bash
cd ev_analytics
```

### Step 2: Install Dependencies
```bash
pip install -r flask_app/requirements.txt
```

### Step 3: Start the Application
```bash
python start_app.py
```

The application will automatically open in your browser at `http://localhost:5000`

---

## Usage

### Home Dashboard
The home page provides an overview of all scenarios with quick stats and summary visualizations.

### Scenario Pages
Each scenario page includes:
- **Persona Introduction** - Understand the user's goals and challenges
- **Interactive Filters** - Filter data by time, location, vehicle type, etc.
- **Key Metrics** - See important KPIs at a glance
- **Visualizations** - Explore data through interactive charts
- **Insights Panel** - Get actionable recommendations

### Dashboard Pages
Comprehensive dashboards for each scenario with:
- Multiple synchronized visualizations
- Real-time data filtering
- Export capabilities

### Story Mode
An interactive 5-scene story that guides you through:
1. The Electric Revolution - Introduction to EV analytics
2. Powering the City - Aarav's charging analysis journey
3. Keeping the Fleet Running - Meera's battery monitoring story
4. Making the Right Choice - Ravi's EV comparison experience
5. The Power of Data - Conclusion and key takeaways

---

## Data Sources

### Charging Patterns (5,000 records)
- Vehicle IDs, neighborhoods, city zones
- Charging start/end times, duration, power consumed
- Station types, user types
- Temporal data (hour, day, month, season)

### Battery Performance (6,100 records)
- 50 fleet vehicles with daily monitoring
- Battery health percentage, state of charge
- Charging cycles, actual vs predicted range
- Driving conditions, temperature
- Vehicle age and replacement indicators

### EV Models (25 records)
- Real-world EV models from Tata, MG, Hyundai, Kia, BYD, etc.
- Battery capacity, range, charging time
- Price, cost per km, CO2 emissions
- Warranty, maintenance costs
- 5-year fuel and emission savings

---

## Visualizations

### Chart Types
1. **Line Charts** - Trends over time
2. **Bar Charts** - Comparisons and rankings
3. **Scatter Plots** - Correlation analysis
4. **Heatmaps** - Geographic and temporal patterns
5. **Pie Charts** - Distribution and proportions
6. **Bubble Charts** - Multi-dimensional analysis
7. **Horizontal Bar Charts** - Rankings
8. **Dual-Axis Charts** - Multiple metrics

### Interactive Features
- Hover tooltips with detailed information
- Zoom and pan capabilities
- Legend toggling
- Responsive resizing
- Click-to-filter

---

## API Endpoints

### Summary
- `GET /api/summary` - Overall platform statistics

### Charging (Scenario 1)
- `GET /api/charging/peak-hours` - Hourly charging patterns
- `GET /api/charging/neighborhood-heatmap` - Geographic charging data
- `GET /api/charging/usage-trends` - Monthly usage trends
- `GET /api/charging/station-type-analysis` - Station type distribution

### Battery (Scenario 2)
- `GET /api/battery/health-trends` - Battery health over time
- `GET /api/battery/range-analysis` - Predicted vs actual range
- `GET /api/battery/driving-conditions` - Performance by condition
- `GET /api/battery/fleet-summary` - Fleet overview statistics

### Models (Scenario 3)
- `GET /api/models/comparison` - Complete model comparison data
- `GET /api/models/efficiency-ranking` - Efficiency rankings
- `GET /api/models/price-vs-range` - Price vs range analysis

---

## Project Structure

```
ev_analytics/
├── README.md                 # This file
├── start_app.py             # Startup script
├── database/
│   └── ev_analytics.db      # SQLite database
├── data/
│   ├── charging_patterns.csv
│   ├── battery_performance.csv
│   ├── ev_models.csv
│   └── fleet_operations.csv
├── flask_app/
│   ├── app.py               # Flask application
│   ├── requirements.txt     # Python dependencies
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   └── images/
│   └── templates/
│       ├── base.html        # Base template
│       ├── index.html       # Home page
│       ├── scenario1.html   # Charging analysis
│       ├── scenario2.html   # Battery performance
│       ├── scenario3.html   # Model comparison
│       ├── dashboard_charging.html
│       ├── dashboard_battery.html
│       ├── dashboard_models.html
│       └── story.html       # Interactive story
└── docs/
    └── screenshot.png
```

---

## Technical Stack

- **Backend**: Flask 2.3.3 (Python)
- **Database**: SQLite 3
- **Frontend**: HTML5, CSS3, Bootstrap 5.3
- **Visualization**: Plotly.js 2.27.0
- **Icons**: Font Awesome 6.4
- **Fonts**: Google Fonts (Inter)

---

## Performance

- **Data Volume**: 27,500+ records
- **Load Time**: < 2 seconds for initial page load
- **Chart Rendering**: < 500ms for most visualizations
- **Database Queries**: Optimized with indexing
- **Responsive**: Works on desktop, tablet, and mobile

---

## Future Enhancements

- [ ] Tableau Server integration for advanced analytics
- [ ] Real-time data streaming from IoT sensors
- [ ] Machine learning models for predictive maintenance
- [ ] User authentication and personalized dashboards
- [ ] Multi-language support
- [ ] Mobile app companion

---

## License

This project is created for educational and demonstration purposes.

---

## Contact

For questions or support, please refer to the project documentation.

---

**Built with passion for sustainable transportation and data-driven decision making.**
