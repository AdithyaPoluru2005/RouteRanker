import streamlit as st
import pandas as pd
import plotly.express as px
import os

# =========================================================
# 1. CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="RouteRanker | Transit Intelligence",
    page_icon="📊",
    layout="wide"
)

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")

MODEL_RESULTS = os.path.join(DATA, "model_results")
INFERENCE = os.path.join(DATA, "inference")
PROCESSED = os.path.join(DATA, "processed")

CITIES = ["delhi", "hyderabad", "bengaluru",
          "chennai", "mumbai", "pune"]

# =========================================================
# 2. VISUAL DESIGN
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F6FA;
    color: #17233B;
}

[data-testid="stHeader"] {
    background-color: #F4F6FA;
}

[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E2E8F0;
}

[data-testid="stSidebar"] * {
    color: #24344D !important;
}

.block-container {
    max-width: 1500px;
    padding-top: 1.8rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    color: #17233B !important;
}

p, label, span {
    color: #43516A;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 3px 10px rgba(20,40,80,0.04);
}

[data-testid="stMetricLabel"] {
    color: #64748B !important;
}

[data-testid="stMetricValue"] {
    color: #2563EB !important;
}

[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    border-radius: 12px;
}

.stButton button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
}

hr {
    border-color: #DCE3EC;
}

</style>
""", unsafe_allow_html=True)

px.defaults.template = "plotly_white"
px.defaults.color_discrete_sequence = [
    "#2563EB", "#14B8A6", "#F59E0B",
    "#8B5CF6", "#F43F5E", "#0891B2"
]

# =========================================================
# 3. FUNCTIONS
# =========================================================

@st.cache_data
def load_csv(path):
    try:
        if os.path.exists(path):
            return pd.read_csv(path)
    except Exception:
        pass
    return pd.DataFrame()


def city_path(folder, city, filename):
    return os.path.join(folder, city, filename)


def get_routes(city):
    return load_csv(
        city_path(PROCESSED, city, "route_profile.csv")
    )


def get_hourly(city):
    return load_csv(
        city_path(PROCESSED, city, "hourly_trip_counts.csv")
    )


def get_inference(filename):
    return load_csv(os.path.join(INFERENCE, filename))


def get_model_result(filename):
    return load_csv(os.path.join(MODEL_RESULTS, filename))


def find_column(df, candidates):
    for candidate in candidates:
        if candidate in df.columns:
            return candidate
    return None


def chart(fig):
    fig.update_layout(
        template="plotly_white",
        height=430,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            color="#26354D",
            size=13
        ),
        title_font=dict(
            color="#17233B",
            size=18
        ),
        margin=dict(
            l=45,
            r=25,
            t=70,
            b=80
        )
    )

    fig.update_xaxes(
        color="#43516A",
        gridcolor="#E5EAF2",
        automargin=True
    )

    fig.update_yaxes(
        color="#43516A",
        gridcolor="#E5EAF2",
        automargin=True
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


def section_title(title, subtitle=None):
    st.markdown(f"## {title}")
    if subtitle:
        st.caption(subtitle)


def safe_metric_columns(df, candidates):
    return [
        c for c in candidates
        if c in df.columns
    ]


# =========================================================
# 4. SIDEBAR
# =========================================================

st.sidebar.markdown("""
# RouteRanker

### Transit Intelligence Platform
""")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Dataset Overview",
        "Exploratory Analysis",
        "Route Analysis",
        "Clustering Results",
        "Model Predictions",
        "Route Optimization",
        "Metrics Comparison",
        "About"
    ]
)

city = st.sidebar.selectbox(
    "Select City",
    CITIES,
    format_func=lambda x: x.title()
)

st.sidebar.markdown("---")
st.sidebar.caption("Public Transit Analysis | Modules 1–7")

routes = get_routes(city)
hourly = get_hourly(city)

# =========================================================
# 5. OVERVIEW
# =========================================================

if page == "Overview":

    st.markdown(
        "<div style='text-align:center;'>"
        "<p style='color:#0F766E;letter-spacing:4px;"
        "font-weight:bold;'>TRANSIT INTELLIGENCE PLATFORM</p>"
        "</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h1 style='text-align:center;color:#17233B;'>"
        "RouteRanker</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;font-size:18px;'>"
        "AI-Powered Public Transit Route Analysis & Optimization"
        "</p>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    total_routes = 0
    total_trips = 0

    city_route_counts = []
    city_trip_counts = []

    for c in CITIES:

        df = get_routes(c)

        route_count = len(df)
        trip_count = 0

        if not df.empty and "total_trips" in df.columns:
            trip_count = df["total_trips"].fillna(0).sum()

        total_routes += route_count
        total_trips += trip_count

        city_route_counts.append(route_count)
        city_trip_counts.append(trip_count)

    selected_routes = len(routes)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Cities Covered", "6")
    col2.metric("Total Routes", f"{total_routes:,}")
    col3.metric("Selected City Routes", f"{selected_routes:,}")
    col4.metric("Scheduled Trips", f"{total_trips:,.0f}")

    st.markdown("---")

    left, right = st.columns([2, 1])

    with left:

        section_title("Route Distribution")

        overview_df = pd.DataFrame({
            "City": [c.title() for c in CITIES],
            "Routes": city_route_counts
        })

        fig = px.bar(
            overview_df,
            x="City",
            y="Routes",
            color="City",
            text="Routes",
            title="Routes Across Six Cities"
        )

        chart(fig)

    with right:

        section_title("Selected City")

        st.metric("City", city.title())
        st.metric("Route Records", f"{len(routes):,}")

        st.info(
            "The project analyses scheduled public transit "
            "service data."
        )

    st.markdown("---")

    section_title("Project Modules")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("### Data Collection")
        st.write("GTFS datasets from six Indian cities.")

    with c2:
        st.markdown("### Data Analysis")
        st.write("EDA, feature engineering and route analysis.")

    with c3:
        st.markdown("### Machine Learning")
        st.write("K-Means, DBSCAN, Random Forest and XGBoost.")

    c4, c5, c6 = st.columns(3)

    with c4:
        st.markdown("### Route Inference")
        st.write("Cluster assignment and route review.")

    with c5:
        st.markdown("### Scenario Simulation")
        st.write("Hypothetical schedule adjustments.")

    with c6:
        st.markdown("### Comparison")
        st.write("Current and simulated metrics.")

    st.markdown("---")

    st.info(
        "Scheduled trips represent service supply. They do not "
        "represent actual passengers, occupancy or demand."
    )

# =========================================================
# 6. DATASET OVERVIEW
# =========================================================

elif page == "Dataset Overview":

    st.title("Dataset Overview")

    if routes.empty:

        st.warning("Route dataset not found.")

    else:

        col1, col2, col3 = st.columns(3)

        col1.metric("Records", f"{len(routes):,}")
        col2.metric("Features", len(routes.columns))
        col3.metric("Selected City", city.title())

        section_title("Dataset Preview")

        st.dataframe(
            routes.head(100),
            use_container_width=True
        )

        section_title("Feature Information")

        info = pd.DataFrame({
            "Column": routes.columns,
            "Data Type": routes.dtypes.astype(str).values,
            "Missing Values": routes.isnull().sum().values
        })

        st.dataframe(
            info,
            use_container_width=True
        )

        section_title("Statistical Summary")

        st.dataframe(
            routes.describe(include="all").fillna(""),
            use_container_width=True
        )

        section_title("Search Routes")

        if "route_id" in routes.columns:

            search = st.text_input("Search Route ID")

            filtered = routes.copy()

            if search:
                filtered = filtered[
                    filtered["route_id"]
                    .astype(str)
                    .str.contains(search, case=False, na=False)
                ]

            st.dataframe(
                filtered,
                use_container_width=True
            )

# =========================================================
# 7. EXPLORATORY ANALYSIS
# =========================================================

elif page == "Exploratory Analysis":

    st.title("Exploratory Data Analysis")

    if routes.empty:

        st.warning("Route dataset unavailable.")

    else:

        if "total_trips" in routes.columns:

            section_title("Scheduled Trips Distribution")

            fig = px.histogram(
                routes,
                x="total_trips",
                nbins=30,
                title="Scheduled Trips per Route"
            )

            chart(fig)

        if "total_stops" in routes.columns:

            section_title("Route Stop Distribution")

            fig = px.histogram(
                routes,
                x="total_stops",
                nbins=30,
                title="Distribution of Stops"
            )

            chart(fig)

        if {"total_trips", "total_stops"}.issubset(routes.columns):

            section_title("Trips vs Stops")

            fig = px.scatter(
                routes,
                x="total_stops",
                y="total_trips",
                hover_data=[
                    c for c in ["route_id"]
                    if c in routes.columns
                ],
                title="Stops vs Scheduled Trips"
            )

            chart(fig)

        if not hourly.empty:

            section_title("Scheduled Trips by Service Hour")

            hour_col = find_column(
                hourly,
                ["departure_service_hour", "hour"]
            )

            count_col = find_column(
                hourly,
                ["trip_count", "total_trips", "count"]
            )

            if hour_col and count_col:

                summary = (
                    hourly.groupby(hour_col)[count_col]
                    .sum()
                    .reset_index()
                    .sort_values(hour_col)
                )

                fig = px.line(
                    summary,
                    x=hour_col,
                    y=count_col,
                    markers=True,
                    title="Scheduled Trips by Hour"
                )

                chart(fig)

        numeric = routes.select_dtypes(include="number")

        if len(numeric.columns) > 1:

            section_title("Correlation Analysis")

            fig = px.imshow(
                numeric.corr(),
                text_auto=True,
                aspect="auto",
                title="Numeric Feature Correlation"
            )

            chart(fig)

# =========================================================
# 8. ROUTE ANALYSIS
# =========================================================

elif page == "Route Analysis":

    st.title("Route Analysis")

    if routes.empty:

        st.warning("Route data unavailable.")

    else:

        if "total_trips" in routes.columns:

            min_trips = float(
                routes["total_trips"].fillna(0).min()
            )

            max_trips = float(
                routes["total_trips"].fillna(0).max()
            )

            if min_trips < max_trips:

                trip_range = st.slider(
                    "Scheduled Trips Range",
                    min_value=min_trips,
                    max_value=max_trips,
                    value=(min_trips, max_trips)
                )

                filtered = routes[
                    routes["total_trips"]
                    .fillna(0)
                    .between(trip_range[0], trip_range[1])
                ]

            else:

                filtered = routes.copy()

            st.metric("Matching Routes", len(filtered))

            st.dataframe(
                filtered,
                use_container_width=True
            )

            section_title("Top Routes by Scheduled Trips")

            top = routes.nlargest(
                min(20, len(routes)),
                "total_trips"
            )

            if "route_id" in top.columns:

                fig = px.bar(
                    top,
                    x="route_id",
                    y="total_trips",
                    title="Top Routes by Scheduled Trips"
                )

                chart(fig)

        else:

            st.info("Scheduled trip feature is unavailable.")

        if "total_stops" in routes.columns:

            section_title("Route Stops")

            fig = px.histogram(
                routes,
                x="total_stops",
                title="Distribution of Route Stops"
            )

            chart(fig)

# =========================================================
# 9. CLUSTERING RESULTS
# =========================================================

elif page == "Clustering Results":

    st.title("Clustering Results")

    algorithm = st.radio(
        "Algorithm",
        ["K-Means", "DBSCAN"],
        horizontal=True
    )

    if algorithm == "K-Means":

        cluster_df = get_inference(
            f"{city}_kmeans_inference.csv"
        )

        cluster_col = "KMeans_Inference_Cluster"

    else:

        cluster_df = get_inference(
            f"{city}_dbscan_inference.csv"
        )

        cluster_col = "DBSCAN_Inference_Cluster"

    if cluster_df.empty:

        st.warning("Clustering data not found.")

    elif cluster_col not in cluster_df.columns:

        st.error(
            f"Expected cluster column '{cluster_col}' not found."
        )

        st.dataframe(cluster_df)

    else:

        cluster_df[cluster_col] = (
            cluster_df[cluster_col].astype(str)
        )

        st.metric("Routes Analysed", len(cluster_df))

        section_title("Cluster Distribution")

        counts = (
            cluster_df[cluster_col]
            .value_counts()
            .rename_axis("Cluster")
            .reset_index(name="Routes")
        )

        fig = px.bar(
            counts,
            x="Cluster",
            y="Routes",
            color="Cluster",
            text="Routes",
            title=f"{algorithm} Cluster Distribution"
        )

        chart(fig)

        selected_clusters = st.multiselect(
            "Select Clusters",
            sorted(cluster_df[cluster_col].unique()),
            default=sorted(cluster_df[cluster_col].unique())
        )

        filtered = cluster_df[
            cluster_df[cluster_col].isin(selected_clusters)
        ]

        if {"total_trips", "total_stops"}.issubset(filtered.columns):

            section_title("Cluster Visualization")

            fig = px.scatter(
                filtered,
                x="total_stops",
                y="total_trips",
                color=cluster_col,
                hover_data=[
                    c for c in ["route_id"]
                    if c in filtered.columns
                ],
                title="Routes by Cluster"
            )

            chart(fig)

        section_title("Cluster Records")

        st.dataframe(
            filtered,
            use_container_width=True
        )

        if algorithm == "DBSCAN":

            noise = (cluster_df[cluster_col] == "-1").sum()

            st.info(
                f"Unassigned/noise routes: {noise}. "
                "These routes require further review and are not "
                "automatically inefficient."
            )

# =========================================================
# 10. MODEL PREDICTIONS
# =========================================================

elif page == "Model Predictions":

    st.title("Machine Learning Predictions")

    predictions = get_model_result(
        "classification_predictions.csv"
    )

    comparison = get_model_result(
        "classification_comparison.csv"
    )

    if predictions.empty:

        st.warning("Classification predictions not found.")

    else:

        city_col = find_column(
            predictions,
            ["city", "City"]
        )

        if city_col:

            city_predictions = predictions[
                predictions[city_col]
                .astype(str)
                .str.lower() == city.lower()
            ]

        else:

            city_predictions = predictions.copy()

        section_title("Prediction Results")

        st.caption(
            "Predictions use proxy labels based on scheduled "
            "trip-frequency categories, not passenger demand."
        )

        if city_predictions.empty:

            st.info("No prediction records for this city.")

        else:

            st.metric(
                "Prediction Records",
                len(city_predictions)
            )

            rf_col = find_column(
                city_predictions,
                [
                    "RandomForest_Prediction",
                    "RF_Prediction",
                    "random_forest_prediction"
                ]
            )

            xgb_col = find_column(
                city_predictions,
                [
                    "XGBoost_Prediction",
                    "XGB_Prediction",
                    "xgb_prediction"
                ]
            )

            if rf_col:

                section_title("Random Forest Predictions")

                rf_counts = (
                    city_predictions[rf_col]
                    .value_counts()
                    .rename_axis("Category")
                    .reset_index(name="Records")
                )

                fig = px.bar(
                    rf_counts,
                    x="Category",
                    y="Records",
                    color="Category",
                    title="Random Forest Prediction Distribution"
                )

                chart(fig)

            if xgb_col:

                section_title("XGBoost Predictions")

                xgb_counts = (
                    city_predictions[xgb_col]
                    .value_counts()
                    .rename_axis("Category")
                    .reset_index(name="Records")
                )

                fig = px.bar(
                    xgb_counts,
                    x="Category",
                    y="Records",
                    color="Category",
                    title="XGBoost Prediction Distribution"
                )

                chart(fig)

            section_title("Prediction Records")

            st.dataframe(
                city_predictions,
                use_container_width=True
            )

    if not comparison.empty:

        section_title("Model Evaluation")

        st.dataframe(
            comparison,
            use_container_width=True
        )

        model_col = find_column(
            comparison,
            ["Model", "model"]
        )

        if model_col:

            metric_cols = [
                c for c in comparison.columns
                if c.lower() in [
                    "accuracy",
                    "precision",
                    "recall",
                    "f1_score",
                    "f1"
                ]
            ]

            if metric_cols:

                plot_df = comparison[
                    [model_col] + metric_cols
                ].copy()

                plot_df[metric_cols] = plot_df[metric_cols].apply(
                    pd.to_numeric,
                    errors="coerce"
                )

                plot_df = plot_df.dropna(
                    subset=metric_cols,
                    how="all"
                )

                if not plot_df.empty:

                    long_df = plot_df.melt(
                        id_vars=model_col,
                        value_vars=metric_cols,
                        var_name="Metric",
                        value_name="Score"
                    )

                    long_df = long_df.dropna(
                        subset=["Score"]
                    )

                    fig = px.bar(
                        long_df,
                        x="Metric",
                        y="Score",
                        color=model_col,
                        barmode="group",
                        title="Model Performance Comparison"
                    )

                    chart(fig)

    st.info(
        "The classification labels are proxy categories based on "
        "scheduled service frequency. They do not represent "
        "passenger demand or overcrowding."
    )

# =========================================================
# 11. ROUTE OPTIMIZATION
# =========================================================

elif page == "Route Optimization":

    st.title("Route Optimization Review")

    review_file = get_inference(
        "route_review_suggestions.csv"
    )

    if not review_file.empty:

        city_col = find_column(
            review_file,
            ["City", "city"]
        )

        if city_col:

            city_review = review_file[
                review_file[city_col]
                .astype(str)
                .str.lower() == city.lower()
            ]

        else:

            city_review = review_file.copy()

        section_title("Routes Flagged for Review")

        st.metric(
            "Routes for Review",
            len(city_review)
        )

        st.dataframe(
            city_review,
            use_container_width=True
        )

    else:

        st.warning("Route review file not found.")

    st.markdown("---")

    section_title("Simulated Schedule Adjustments")

    simulated = get_inference(
        f"{city}_simulated_routes.csv"
    )

    if simulated.empty:

        st.warning("Simulated dataset not found.")

    else:

        st.caption(
            "These values are hypothetical schedule adjustments."
        )

        original_col = find_column(
            simulated,
            ["Original_Trips"]
        )

        simulated_col = find_column(
            simulated,
            ["Simulated_Trips"]
        )

        if original_col and simulated_col:

            original_total = simulated[original_col].sum()
            simulated_total = simulated[simulated_col].sum()

            c1, c2 = st.columns(2)

            c1.metric(
                "Original Scheduled Trips",
                f"{original_total:,.0f}"
            )

            c2.metric(
                "Simulated Scheduled Trips",
                f"{simulated_total:,.0f}",
                delta=f"{simulated_total-original_total:,.0f}"
            )

            chart_df = pd.DataFrame({
                "Scenario": ["Current", "Simulated"],
                "Scheduled Trips": [
                    original_total,
                    simulated_total
                ]
            })

            fig = px.bar(
                chart_df,
                x="Scenario",
                y="Scheduled Trips",
                color="Scenario",
                title="Current vs Simulated Schedule"
            )

            chart(fig)

        st.dataframe(
            simulated,
            use_container_width=True
        )

    st.info(
        "Simulated changes are hypothetical. They are not "
        "validated real-world service improvements."
    )

# =========================================================
# 12. METRICS COMPARISON
# =========================================================

elif page == "Metrics Comparison":

    st.title("Current vs Simulated Results")

    comparison = get_inference(
        "simulation_comparison.csv"
    )

    if comparison.empty:

        st.warning("Comparison dataset not found.")

    else:

        section_title("Six-City Comparison")

        st.dataframe(
            comparison,
            use_container_width=True
        )

        city_col = find_column(
            comparison,
            ["City", "city"]
        )

        if city_col:

            selected = comparison[
                comparison[city_col]
                .astype(str)
                .str.lower() == city.lower()
            ]

        else:

            selected = pd.DataFrame()

        if not selected.empty:

            row = selected.iloc[0]

            st.markdown("---")

            section_title(f"{city.title()} Metrics")

            original_routes = find_column(
                comparison,
                ["Original_Routes"]
            )

            simulated_routes = find_column(
                comparison,
                ["Simulated_Routes"]
            )

            original_trips = find_column(
                comparison,
                ["Original_Scheduled_Trips"]
            )

            simulated_trips = find_column(
                comparison,
                ["Simulated_Scheduled_Trips"]
            )

            if original_routes and simulated_routes:

                c1, c2 = st.columns(2)

                c1.metric(
                    "Original Routes",
                    f"{row[original_routes]:,.0f}"
                )

                c2.metric(
                    "Simulated Routes",
                    f"{row[simulated_routes]:,.0f}"
                )

            if original_trips and simulated_trips:

                c3, c4 = st.columns(2)

                c3.metric(
                    "Original Scheduled Trips",
                    f"{row[original_trips]:,.0f}"
                )

                c4.metric(
                    "Simulated Scheduled Trips",
                    f"{row[simulated_trips]:,.0f}",
                    delta=f"{row[simulated_trips]-row[original_trips]:,.0f}"
                )

        original_col = find_column(
            comparison,
            ["Original_Scheduled_Trips"]
        )

        simulated_col = find_column(
            comparison,
            ["Simulated_Scheduled_Trips"]
        )

        if city_col and original_col and simulated_col:

            section_title("Scheduled Trips Across Cities")

            chart_df = comparison[
                [city_col, original_col, simulated_col]
            ].copy()

            chart_df[original_col] = pd.to_numeric(
                chart_df[original_col],
                errors="coerce"
            )

            chart_df[simulated_col] = pd.to_numeric(
                chart_df[simulated_col],
                errors="coerce"
            )

            long_df = chart_df.melt(
                id_vars=city_col,
                value_vars=[
                    original_col,
                    simulated_col
                ],
                var_name="Scenario",
                value_name="Scheduled Trips"
            )

            fig = px.bar(
                long_df,
                x=city_col,
                y="Scheduled Trips",
                color="Scenario",
                barmode="group",
                title="Current vs Simulated Scheduled Trips"
            )

            chart(fig)

        st.info(
            "Reducing scheduled trips alone does not prove that "
            "service quality or efficiency has improved."
        )

# =========================================================
# 13. ABOUT
# =========================================================

elif page == "About":

    st.title("About RouteRanker")

    st.markdown("""
    ### Project Objective

    RouteRanker is an AI-powered public transit route
    analysis and optimization platform.

    It integrates dataset analysis, route profiling,
    machine learning clustering, classification predictions,
    route review suggestions and hypothetical simulations.

    ### Technologies

    - Python
    - Pandas
    - Scikit-learn
    - K-Means
    - DBSCAN
    - Random Forest
    - XGBoost
    - Streamlit
    - Plotly

    ### Project Modules

    1. Data Collection
    2. Feature Engineering
    3. Exploratory Data Analysis
    4. Data Preprocessing
    5. Machine Learning
    6. Model Inference and Route Optimization
    7. Frontend and Interactive Dashboard

    ### Cities Covered

    Delhi, Hyderabad, Bengaluru, Chennai, Mumbai and Pune.

    ### Important Limitations

    - Scheduled trips are not actual passenger counts.
    - Clusters do not automatically indicate efficiency.
    - Classification uses proxy labels.
    - Simulations are hypothetical.
    - Route merging and splitting require additional evidence.
    """)

    st.success(
        "RouteRanker | Transit Intelligence Platform"
    )