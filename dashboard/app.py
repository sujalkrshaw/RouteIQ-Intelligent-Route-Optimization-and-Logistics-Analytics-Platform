import streamlit as st
import pandas as pd
import plotly.express as px
from src.route_optimizer import RouteOptimizer

from src.network_visualizer import draw_route




# ------------------
# PAGE CONFIG
# ------------------

st.set_page_config(
    page_title="RouteIQ",
    page_icon="🚚",
    layout="wide"
)

st.markdown("""
<style>

/* Sidebar Background */
[data-testid="stSidebar"]{
    background: #1f2235;
}

/* Navigation Box */
div[role="radiogroup"] > label {
    background-color: #2b2f48;
    border: 1px solid #3a3f5c;
    border-radius: 12px;
    padding: 12px;
    margin-bottom: 10px;
    transition: 0.3s;
}

/* Hover Effect */
div[role="radiogroup"] > label:hover {
    background-color: #38406b;
    border-color: #4e7cff;
    transform: translateX(5px);
}

/* Selected Item */
div[role="radiogroup"] > label[data-baseweb="radio"] input:checked + div {
    color: #4e7cff !important;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>

/* KPI Cards */

[data-testid="stMetric"] {

    background: linear-gradient(
        135deg,
        #1e293b,
        #111827
    );

    border: 1px solid #334155;

    padding: 20px;

    border-radius: 18px;

    box-shadow: 0px 4px 15px rgba(
        0,
        0,
        0,
        0.35
    );

    transition: all 0.3s ease;
}

/* Hover Effect */

[data-testid="stMetric"]:hover {

    transform: translateY(-5px);

    border: 1px solid #3b82f6;

    box-shadow: 0px 0px 20px rgba(
        59,
        130,
        246,
        0.5
    );
}

/* Metric Label */

[data-testid="stMetricLabel"] {

    color: #94a3b8 !important;

    font-size: 14px !important;

    font-weight: 600 !important;
}

/* Metric Value */

[data-testid="stMetricValue"] {

    color: #ffffff !important;

    font-size: 34px !important;

    font-weight: 700 !important;
}

</style>
""", unsafe_allow_html=True)

# Load Data
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

csv_path = os.path.join(
    BASE_DIR,
    "data",
    "routes.csv"
)

df = pd.read_csv(csv_path)

# KPI Calculations
total_routes = len(df)

avg_distance = round(
    df["distance"].mean(),
    2
)

avg_cost = round(
    df["cost"].mean(),
    2
)

total_cost = round(
    df["cost"].sum(),
    2
)

efficiency = 92

carbon_saved = 18

# ------------------
# SIDEBAR
# ------------------

st.sidebar.title("🚚 RouteIQ")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Route Optimizer",
        "Traffic Simulator",
        "Analytics",
        "Business Insights",
        "About Project"
    ]
)

# ------------------
# DASHBOARD PAGE
# ------------------

if page == "Dashboard":

    st.markdown("""<h1 style="text-align:center;color:white;padding:15px;border-radius:15px;background:linear-gradient(90deg,#2563eb,#7c3aed);">🚚 RouteIQ Dashboard</h1>""", unsafe_allow_html=True)

    st.sidebar.markdown("""# 🚚 RouteIQ### Intelligent Logistics Platform""")
    st.markdown("""<h2 style='color:white;padding:10px;border-left:5px solid #3b82f6;background:#111827;border-radius:10px;'>📊 Business Performance Overview</h2>""", unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
      st.metric(
        "Routes Optimized",
        total_routes
    )

    with col2:
     st.metric(
        "Average Cost",
        f"₹{avg_cost}"
    )

    with col3:
     st.metric(
        "Efficiency Score",
        "92%"
    )

    with col4:
     st.metric(
        "Carbon Saved",
        "18%"
    )

    col1, col2, col3, col4 = st.columns(4, gap="large")

    with col1:
     st.metric(
        "Total Routes",
        total_routes
    )

    with col2:
     st.metric(
        "Avg Distance",
        f"{avg_distance} KM"
    )
 
    with col3:
     st.metric(
        "Avg Cost",
        f"₹{avg_cost}"
    )

    with col4:
     st.metric(
        "Carbon Saved",
        f"{carbon_saved}%"
    )


    st.markdown("---")

    data = pd.DataFrame({
        "Month": [
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May",
            "Jun"
        ],
        "Routes": [
            100,
            200,
            350,
            500,
            700,
            900
        ]
    })

    fig = px.line(
        data,
        x="Month",
        y="Routes",
        title="Route Growth Trend",
         markers=True
    )
    fig.update_layout(
         paper_bgcolor="#111827",
         plot_bgcolor="#111827",
         font_color="white",
         height=500
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ------------------
# ROUTE OPTIMIZER
# ------------------

elif page == "Route Optimizer":

    st.title("🛣 Route Optimizer")

    optimizer = RouteOptimizer()

    optimizer.load_from_csv(
        csv_path
    )

    nodes = list(
        optimizer.graph.keys()
    )

    source = st.selectbox(
        "Source",
        nodes
    )

    destination = st.selectbox(
        "Destination",
        nodes
    )

    route_type = st.selectbox(
        "Optimization Type",
        [
            "Fastest Route",
            "Shortest Route",
            "Cheapest Route",
            "Eco Route"
        ]
    )

    if st.button("Find Route"):

        try:

            path, distance = optimizer.get_shortest_path(
                source,
                destination
            )

            if path:

                st.success(
                    "Optimal Route Generated"
                )

                st.info(
                    " → ".join(path)
                )

                fig = draw_route(
                     optimizer.graph,
                     path
                )

                st.pyplot(fig)

                eta = round(
                    distance * 1.5,
                    2
                )

                cost = round(
                    distance * 5,
                    2
                )

                carbon = round(
                    distance * 0.12,
                    2
                )

                st.write(
                    f"Distance : {distance} KM"
                )

                st.write(
                    f"ETA : {eta} Minutes"
                )

                st.write(
                    f"Cost : ₹{cost}"
                )

                st.write(
                    f"CO₂ : {carbon} KG"
                )

            else:

                st.error(
                    "No route found"
                )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )

# ------------------
# TRAFFIC SIMULATOR
# ------------------

elif page == "Traffic Simulator":

    st.title("🚦 Traffic Simulator")

    traffic = st.slider(
        "Traffic Level",
        0,
        100,
        40
    )

    if traffic < 30:

        st.success(
            "Low Traffic"
        )

    elif traffic < 70:

        st.warning(
            "Moderate Traffic"
        )

    else:

        st.error(
            "Heavy Traffic"
        )

    st.progress(
        traffic
    )

# ------------------
# ANALYTICS
# ------------------

elif page == "Analytics":

    st.title("📊 Logistics Analytics")

    data = pd.DataFrame({

        "Route": [
            "R1",
            "R2",
            "R3",
            "R4"
        ],

        "Distance": [
            18,
            25,
            15,
            30
        ],

        "Cost": [
            90,
            130,
            75,
            160
        ]
    })

    fig1 = px.bar(
        data,
        x="Route",
        y="Distance",
        title="Distance Comparison"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    fig2 = px.pie(
        data,
        names="Route",
        values="Cost",
        title="Cost Distribution"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ------------------
# ABOUT
# ------------------

elif page == "Business Insights":

    st.title("📈 Business Insights")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Total Cost",
            f"₹{total_cost}"
        )

        st.metric(
            "Average Distance",
            f"{avg_distance} KM"
        )

    with col2:

        st.metric(
            "Efficiency Score",
            f"{efficiency}%"
        )

        st.metric(
            "Carbon Reduction",
            f"{carbon_saved}%"
        )

    st.success(
        "Route Optimization is reducing cost and improving efficiency."
    )

else:

    st.title("ℹ About RouteIQ")

    st.write("""
    RouteIQ is an Intelligent Route Optimization
    and Logistics Analytics Platform.

    Features:

    • Graph Algorithms

    • BFS & DFS

    • Dijkstra Algorithm

    • Route Optimization

    • Traffic Simulation

    • Logistics Analytics

    • Carbon Footprint Tracking

    • Interactive Dashboard
    """)