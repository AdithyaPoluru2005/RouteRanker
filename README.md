# RouteRanker – AI-Powered Public Transit Route Optimization

RouteRanker is a data-analysis and machine-learning project that explores scheduled public-transit route patterns across six Indian cities and presents analysis, model results, and hypothetical schedule simulations in an interactive Streamlit dashboard.

> **Important limitation:** The project uses GTFS scheduled-service data. Scheduled trips and stop counts are not actual passenger counts, passenger demand, occupancy, or evidence of overcrowding. Model-generated clusters and review flags are exploratory signals—not proof that a route is inefficient. Simulations are hypothetical and are not validated operational recommendations.

## Project Objectives

- Explore public-transit GTFS data across six Indian cities.
- Engineer route and time-related features and inspect scheduled-service patterns.
- Preprocess route-level features consistently.
- Explore route groupings with K-Means and DBSCAN.
- Demonstrate classification with Random Forest and XGBoost using proxy labels derived from scheduled-trip frequency.
- Identify unusual records for further review.
- Show hypothetical schedule-adjustment scenarios and compare current and simulated scheduled-trip metrics.
- Provide an interactive dashboard for exploration.

## Cities Covered

- Delhi
- Hyderabad
- Bengaluru
- Chennai
- Mumbai
- Pune

## Data Source and Format

The project dataset is based on GTFS/GTFS-style public-transit data from the Lepton Software India Transit dataset.

GTFS files used or examined include:

- `routes.txt` – route identifiers and route attributes.
- `trips.txt` – trips associated with routes and service IDs.
- `stop_times.txt` – stop sequence and scheduled times for trips.
- `stops.txt` – stop identifiers and stop information.
- `calendar.txt` and, where available, `calendar_dates.txt` – service-day information.
- Optional files such as `frequencies.txt` and `shapes.txt` may provide additional information where available.

Raw data is not necessarily included in the repository. If it is excluded by `.gitignore`, users must obtain the dataset and place it in the expected local folders before running data-processing notebooks. Keep original source files unchanged.

## Project Workflow

1. **Data Collection:** Obtain and organize city GTFS files.
2. **Feature Engineering:** Build route profiles and time-related/scheduled-service features.
3. **EDA:** Explore route profiles, scheduled trips, time patterns, and city differences.
4. **Preprocessing:** Prepare and scale selected route-level features.
5. **Model Development:** Evaluate K-Means and DBSCAN clustering.
6. **Inference and Review:** Produce cluster assignments, classification demonstration predictions, and unusual-route review flags.
7. **Simulation:** Create separate hypothetical route schedule scenarios and compare metrics.
8. **Dashboard:** Explore data, analyses, model results, and simulated comparisons in Streamlit.

## Repository Structure

```text
RouteRanker/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   ├── raw/
│   ├── processed/
│   ├── model_ready/
│   ├── model_results/
│   └── inference/
├── notebooks/
│   ├── Module4_Data_Preprocessing.ipynb
│   ├── Module5_Model_Development_Evaluation.ipynb
│   ├── Module6_Model_Inference_Route_Optimization.ipynb
│   └── Module7_Streamlit_Dashboard.ipynb
└── reports/
    ├── Module5_Report.md
    ├── Module6_Report.md
    └── ...
```

*Folder and notebook contents may evolve as the project is updated.*

## Modules Completed

### Module 1 – Data Collection

Collected and organized GTFS data for the selected cities and inspected the available files and data structure.

### Module 2 – Feature Engineering

Created route-profile and time-related features, including scheduled trip counts and stop-related summaries, and documented the resulting data.

### Module 3 – Exploratory Data Analysis

Explored route-level distributions, scheduled service by hour, city comparisons, and service-time patterns using plots and summaries.

### Module 4 – Data Preprocessing

Prepared city-level route datasets and scaled the selected numerical features (`total_trips` and `total_stops`). City-specific scaling was used and transformation-equivalent scaler objects were saved for reuse.

### Module 5 – Model Development and Evaluation

Applied K-Means and DBSCAN to prepared route-level features, compared clustering results and evaluation metrics, and saved model artifacts and report outputs.

### Module 6 – Inference and Route-Review Simulation

Applied saved clustering models to route records, produced classification demonstration predictions, identified records flagged for review, and created separate hypothetical scheduled-trip simulation datasets and comparison outputs.

The classification target categories were proxy labels based on scheduled-trip frequency—not verified route-performance or passenger-demand labels. The inference demonstrations used existing project records rather than a separate unseen GTFS dataset.

### Module 7 – Streamlit Dashboard

Developed an interactive Streamlit dashboard integrating dataset overview, analysis, route information, clustering results, model predictions, route-review/simulation outputs, and current-versus-simulated comparison.

## Dashboard Features

- Project home and city coverage summary.
- City selection.
- Dataset overview and preview.
- Exploratory data analysis visualizations.
- Route analysis.
- K-Means and DBSCAN clustering results.
- Random Forest and XGBoost classification demonstration outputs.
- Unusual-route review and route-review suggestions.
- Hypothetical route schedule simulation.
- Current-versus-simulated comparison metrics and visualizations.
- Project information/about section.

Dashboard outputs are exploratory. Review flags should be checked against data quality and operational context. The current simulation does not establish that service changes improve passenger outcomes; route merging or splitting requires supporting geographic, connectivity, travel-time, and demand evidence.

## Technology Stack

- Python
- pandas
- NumPy
- scikit-learn
- XGBoost
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Jupyter Notebook
- joblib

## Installation and Execution

### 1. Clone the Repository

```bash
git clone YOUR-GITHUB-REPOSITORY-URL
cd RouteRanker
```

Replace `YOUR-GITHUB-REPOSITORY-URL` with the URL of your GitHub repository.

### 2. Create a Virtual Environment (Recommended)

On Windows:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies

```cmd
python -m pip install -r requirements.txt
```

### 4. Prepare the Data

Obtain the required GTFS datasets and place them in the project's expected local `data/raw/` folders. Check the notebooks and application code for the exact filenames and paths expected by your local version.

### 5. Run the Dashboard

Open CMD in the project folder and run:

```cmd
python -m streamlit run app.py
```

The dashboard will open in your browser. The local address is usually:

```text
http://localhost:8501
```

To stop the dashboard, press `Ctrl + C` in the terminal.

## Reports and Outputs

Module reports and model/inference outputs are stored under `reports/`, `data/model_results/`, and `data/inference/`, as applicable.

Generated files and model artifacts may be versioned if they are small enough and permitted by the repository's Git configuration.

## Interpretation and Limitations

- GTFS primarily represents scheduled service; it does not directly provide passenger counts or occupancy.
- Scheduled-trip frequency is a supply-side measure, not passenger demand.
- Proxy classification labels are derived from scheduled-trip frequency and are not ground truth.
- The inference demonstrations are not evaluations on a separate unseen dataset.
- DBSCAN review flags indicate unusual feature-space observations, not confirmed inefficiency.
- Schedule-adjustment scenarios are hypothetical. A lower scheduled-trip count is not inherently a better network.
- Merge/split recommendations require evidence not currently established by the selected route-profile features.
- Results should be validated with transit operators, operational data, passenger demand, geography, and travel-time evidence before real-world use.

## Future Work

- Integrate reliable passenger-demand and occupancy data.
- Incorporate route geometry, stop connectivity, travel times, and service constraints.
- Validate models on genuinely unseen data.
- Develop interactive scenario controls and stronger evidence-based optimization methods.
- Evaluate simulations with operational and passenger-service metrics.
- Explore deployment options and stakeholder feedback.

## Acknowledgements and Data Attribution

Data attribution and licensing should be checked against the dataset provider and individual feed sources. Please review the original dataset terms before redistributing data.
