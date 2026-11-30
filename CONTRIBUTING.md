# Contributing to UK Population Tracker GB

Thank you for considering contributing to **UK Population Tracker GB**.

This project combines synthetic population data generation, MongoDB storage, Polars analytics, geographic visualisation, and Flask dashboard development. Contributions that improve reliability, performance, usability, documentation, testing, or analytics are always welcome.

---

## 📑 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#-how-can-i-contribute)
- [Development Setup](#-development-setup)
- [Project Workflow](#-project-workflow)
- [Testing](#-testing)
- [Pull Request Process](#-pull-request-process)
- [Project Architecture](#-project-architecture)

---

## Code of Conduct

By participating in this project, you agree to maintain a respectful, welcoming, and collaborative environment for all contributors.

---

## 🛠️ How Can I Contribute?

### 🐛 Reporting Bugs

If you discover a bug:

- Check existing Issues first.
- Provide clear reproduction steps.
- Include screenshots where useful.
- Include tracebacks and console output when available.
- State your operating system and Python version.

### ✨ Suggesting Enhancements

Enhancement ideas are encouraged.

Examples include:

- Forecasting and predictive analytics
- Geographic drill-down functionality
- Dashboard improvements
- MongoDB optimisation
- New visualisations
- Data engineering improvements

Please open an Issue before undertaking large development efforts.

### 📚 Documentation Improvements

Documentation contributions are highly valued.

Examples:

- README improvements
- Setup troubleshooting
- Development workflow updates
- Architecture explanations
- Deployment guidance

---

## 🚀 Development Setup

### Clone the Repository

```bash
git clone https://github.com/reory/uk-population-tracker.git
cd uk-population-tracker
```

### Create a Virtual Environment

#### Windows

```powershell
python -m venv venv
venv\Scripts\activate
```

#### Linux / Mac

```bash
python -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Install MongoDB

MongoDB Community Server must be installed and running.

Verify MongoDB connectivity:

```bash
mongosh
```

or:

```bash
python -m processing.mongo_client
```

---

## ⚠️ Important First-Time Setup

A newly cloned repository does **not** contain any historical population data.

Before running the dashboard, contributors must generate the MongoDB population history.

### Generate Historical Population Records

```bash
python -m processing.monthly_runner
```

This creates:

```text
24 months
12 UK regions
288 records
```

stored in:

```text
uk_population_tracker.snapshots
```

### Verify Population Records

```bash
python -m processing.load_population
```

Expected output:

```text
shape: (288, 6)
```

### Generate Dashboard Map Assets

```bash
python -m processing.map_regions
```

This creates the choropleth images used by Flask:

```text
population_map.png
population_change_map.png
percentage_change_map.png
```

---

## 🔄 Project Workflow

The project pipeline is:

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

Understanding this flow will make debugging and feature development much easier.

---

## 🧪 Testing

Run the complete test suite:

```bash
pytest
```

Skip live MongoDB connectivity tests:

```bash
pytest -m "not live"
```

Run an individual test file:

```bash
pytest tests/test_database.py
```

Before opening a pull request:

```bash
pytest
```

should complete successfully.

---

## 🔀 Pull Request Process

1. Fork the repository.
2. Create a feature branch.

```bash
git checkout -b feature/my-improvement
```

3. Make your changes.
4. Run tests.

```bash
pytest
```

5. Commit with a clear commit message.

```bash
git commit -m "feat: add demographic growth analysis"
```

6. Push your branch.

```bash
git push origin feature/my-improvement
```

7. Open a Pull Request.

Include:

- What changed
- Why it changed
- Testing performed
- Screenshots if UI changes were made

---

## 📁 Project Architecture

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
├── data_generation/
│
├── visualisation/
│
├── tests/
│
├── run.py
├── README.md
├── CONTRIBUTING.md
└── requirements.txt
```

### Key Components

#### monthly_runner.py

Generates synthetic population history and populates MongoDB.

#### load_population.py

Loads MongoDB snapshot data into Polars DataFrames.

#### trends.py

Calculates growth metrics and regional rankings.

#### summary.py

Builds summary statistics and dashboard-ready datasets.

#### map_regions.py

Generates choropleth map assets from analytical data.

#### app/

Provides Flask routes, templates, and dashboard functionality.

---

## ✅ Contribution Guidelines

Please:

- Follow PEP 8 style standards.
- Keep pull requests focused and manageable.
- Include tests when adding new functionality.
- Update README and documentation when workflows change.
- Avoid introducing breaking changes without discussion.
- Preserve the existing analytics pipeline architecture.

---

Happy coding! 😁

**Built by Roy Peters**