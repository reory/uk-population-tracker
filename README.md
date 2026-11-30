# 🗺️ UK Population Tracker GB

![Last Commit](https://img.shields.io/github/last-commit/reory/uk-population-tracker?cacheSeconds=60)
![Repo Size](https://img.shields.io/github/repo-size/reory/uk-population-tracker?cacheSeconds=60)
![License](https://img.shields.io/badge/License-MIT-green)

![Faker](https://img.shields.io/badge/Faker-Data_Generation-ff69b4?style=flat-square)
![Flask](https://img.shields.io/badge/flask-%23000.svg?style=for-the-badge&logo=flask&logoColor=white)
![GeoPandas](https://img.shields.io/badge/GeoPandas-%23139C5C.svg?style=for-the-badge)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-%23ffffff.svg?style=for-the-badge&logo=matplotlib&logoColor=black)](https://matplotlib.org/)
![Mimesis](https://img.shields.io/badge/Mimesis-Fake_Data_Generation-darkgreen?style=for-the-badge&logo=python&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-%234ea94b.svg?style=for-the-badge&logo=mongodb&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Polars](https://img.shields.io/badge/Polars-%23CD792C.svg?style=for-the-badge&logo=polars&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)

An end-to-end population analytics platform that generates synthetic UK regional population data, stores it in MongoDB, performs trend analysis with Polars, and visualises the results through Flask dashboards, Plotly charts, and geospatial maps.

---

## 📑 Table of Contents

- [Demo](#demo-video)
- [The Problem](#-the-problem)
- [The Solution](#-the-solution)
- [Features](#-features)
- [Gallery](#-gallery)
- [Important First-Time Setup](#️-important-first-time-setup)
- [Installation & Setup](#️-installation--setup)
- [Generate Historical Population Data](#️-generate-historical-population-data)
- [Verify Population Data](#-verify-population-data)
- [Generate Map Assets](#️-generate-map-assets)
- [Launch the Dashboard](#-launch-the-dashboard)
- [Processing Pipeline](#-processing-pipeline)
- [Project Structure](#-project-structure)
- [Testing](#-testing)
- [Tech Stack](#️-tech-stack)
- [Roadmap Features](#️-roadmap-features)

---

## 🎥 Demo Video

▶️ Watch the demo:
[Click here to watch the demo](https://github.com/user-attachments/assets/9f45b18d-170a-444f-898b-2364581d108c)

---

## 🚨 The Problem

UK population datasets are difficult to analyse spatially without combining historical data, trend calculations, and geographic boundary information.

---

## ✅ The Solution

UK Population Tracker generates synthetic population histories, stores them in MongoDB, calculates regional growth patterns, and presents the results through an interactive Flask dashboard and geospatial visualisations.

---

## 🚀 Features

- Synthetic population history generation
- MongoDB-backed storage layer
- Trend calculations using Polars
- Region ranking and growth analysis
- Static choropleth maps using GeoPandas
- Interactive Plotly dashboards
- Dark-themed Flask frontend
- Automated monthly population simulation

---

## 📸 Screenshots

<details>
    <summary>view screenshots</summary>

### Main Dashboard
- Main dashboard providing a high-level overview of UK population metrics, leading growth regions, and navigation to analytical views.
![](screenshots/7.png)
---
### Population Trends Chart
- Interactive trend analysis comparing percentage population growth across all UK regions.
![](screenshots/1.png)
---
### Summary Table Chart
- Executive summary table displaying regional populations, absolute change, and percentage growth at a glance.
![](screenshots/1a.png)
---
### Interactive Growth Map
- Interactive geospatial dashboard enabling exploration of regional population trends through dynamic choropleth mapping.
![](screenshots/2.png)
---
### Interactive Population Map
- Interactive population density map visualising total population distribution across UK regions, with hover-enabled geographic exploration.
![](screenshots/3.png)
---
### Total Regional Population
- Static choropleth map generated with GeoPandas and Matplotlib, visualising regional population distribution across the United Kingdom.
![](screenshots/4.png)
---
### Numerical Population Region Changes
- Static choropleth map visualising net population change across UK regions over the reporting period
![](screenshots/5.png)
---
### UK Population Percentage Changes
- GeoPandas-generated choropleth displaying relative population growth rates by region.
![](screenshots/6.png)

</details>

---

## ⚠️ Important First-Time Setup

This project requires a populated MongoDB database before the dashboard can function.

A fresh clone contains:

```text
Code ✅
MongoDB schema ✅
Historical population snapshots ❌
```

You must generate the population history before launching the application.

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/reory/uk-population-tracker.git
cd uk-population-tracker
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate:

#### Windows

```powershell
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and Start MongoDB

Ensure MongoDB Community Server is installed and running.

Verify with:

```bash
mongosh
```

or:

```bash
python -m processing.mongo_client
```

---

## 🗄️ Generate Historical Population Data

Populate MongoDB with synthetic monthly population records:

```bash
python -m processing.monthly_runner
```

This generates:

```text
24 months
12 UK regions
288 population records
```

stored in:

```text
uk_population_tracker.snapshots
```

---

## ✅ Verify Population Data

Check the generated records:

```bash
python -m processing.load_population
```

Expected output:

```text
shape: (288, 6)
```

with columns similar to:

```text
date
region_code
population
pct_change
change
```

---

## 🗺️ Generate Map Assets

Generate the choropleth map images used by the dashboard:

```bash
python -m processing.map_regions
```

This generates approximately:

```text
app/static/images/population_map.png
app/static/images/population_change_map.png
app/static/images/percentage_change_map.png
```

---

## 🚀 Launch the Dashboard

```bash
python run.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## 🔄 Processing Pipeline

<details>
    <summary>click here</summary>

```text
monthly_runner.py
        │
        ▼
MongoDB
        │
        ▼
load_population.py
        │
        ▼
trends.py
        │
        ▼
summary.py
        │
        ▼
map_regions.py
        │
        ▼
Flask Dashboard
```

</details>

---

## 📁 Project Structure

<details>
    <summary>view project structure</summary>

```text
uk-population-tracker/
│
├── app/
│   ├── routes.py
│   ├── templates/
│   └── static/
│
├── processing/
│   ├── mongo_client.py
│   ├── monthly_runner.py
│   ├── load_population.py
│   ├── trends.py
│   ├── summary.py
│   ├── map_regions.py
│   └── wide_format.py
│
├── visualisation/
├── data_generation/
├── tests/
├── screenshots/
├── run.py
├── requirements.txt
├── README.md
└── CONTRIBUTING.md
```

</details>

---

## 🧪 Testing
<details>
	<summary>click here</summary>

Run the full test suite:

```bash
pytest
```

Skip live MongoDB tests:

```bash
pytest -m "not live"
```

</details>

---

## 🛠️ Tech Stack

- **Python** – Application backend and analytics engine.
- **Flask** – Dashboard web framework.
- **MongoDB** – Population data storage.
- **Polars** – Trend analysis and aggregation.
- **Pandas** – Data transformation utilities.
- **GeoPandas** – Geographic boundary processing.
- **Plotly** – Interactive visualisations.
- **Matplotlib** – Static map generation.
- **Faker** – Synthetic data generation.
- **Mimesis** – Population simulation and noise injection.

---

## 🛣️ Roadmap Features

- [ ] City-level drill-down analysis
- [ ] London borough mapping
- [ ] Additional regional comparisons
- [ ] Population forecasting models
- [ ] Prophet-based forecasting engine

---

**Built by Roy Peters 😁**
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Roy%20Peters-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/roy-p-74980b382/)