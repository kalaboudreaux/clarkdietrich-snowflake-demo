import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
import pydeck as pdk
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from utils.styles import apply_custom_css, page_header, wow_metric
from utils.data_generator import generate_route_data, generate_fleet_telematics

st.set_page_config(page_title="Route Optimization | ClarkDietrich", page_icon="🚛", layout="wide")
apply_custom_css()
page_header("🚛 Route Optimization & Telematics", "Real-time fleet intelligence with geospatial analytics")

col1, col2, col3, col4 = st.columns(4)
with col1:
    wow_metric("-15%", "Miles Driven")
with col2:
    wow_metric("-18%", "Fuel Costs")
with col3:
    wow_metric("+12%", "On-Time Delivery")
with col4:
    wow_metric("$890K", "Annual Savings")

st.markdown("---")

routes_df = generate_route_data()
fleet_df = generate_fleet_telematics()

tab1, tab2, tab3 = st.tabs(["🗺️ Route Map", "📊 Fleet Telematics", "💰 Savings Analysis"])

with tab1:
    st.subheader("Delivery Network - Optimized Routes")

    arc_data = []
    for _, row in routes_df.iterrows():
        arc_data.append({
            "source_position": [row['origin_lon'], row['origin_lat']],
            "target_position": [row['dest_lon'], row['dest_lat']],
            "source_name": row['origin'],
            "target_name": row['destination'],
        })

    arc_layer = pdk.Layer(
        "ArcLayer",
        data=arc_data,
        get_source_position="source_position",
        get_target_position="target_position",
        get_source_color=[41, 181, 232, 200],
        get_target_color=[17, 86, 127, 200],
        get_width=3,
        pickable=True,
    )

    origins = routes_df[['origin', 'origin_lat', 'origin_lon']].drop_duplicates()
    origins.columns = ['name', 'lat', 'lon']
    origins['color'] = [[255, 107, 53, 220]] * len(origins)
    origins['size'] = 800

    destinations = routes_df[['destination', 'dest_lat', 'dest_lon']].drop_duplicates()
    destinations.columns = ['name', 'lat', 'lon']
    destinations['color'] = [[41, 181, 232, 200]] * len(destinations)
    destinations['size'] = 400

    all_points = pd.concat([origins, destinations])

    scatter_layer = pdk.Layer(
        "ScatterplotLayer",
        data=all_points,
        get_position=["lon", "lat"],
        get_fill_color="color",
        get_radius="size",
        pickable=True,
    )

    view_state = pdk.ViewState(
        latitude=39.8,
        longitude=-83.5,
        zoom=5.2,
        pitch=45,
    )

    deck = pdk.Deck(
        layers=[arc_layer, scatter_layer],
        initial_view_state=view_state,
        tooltip={"text": "{source_name} → {target_name}"},
        map_style="mapbox://styles/mapbox/dark-v10"
    )
    st.pydeck_chart(deck)

    st.markdown("**Route Details**")
    display_routes = routes_df[['route_id', 'origin', 'destination', 'distance_miles',
                                'optimized_distance', 'load_weight_tons']].copy()
    display_routes['savings_miles'] = display_routes['distance_miles'] - display_routes['optimized_distance']
    display_routes['savings_pct'] = ((display_routes['savings_miles'] / display_routes['distance_miles']) * 100).round(1)
    display_routes.columns = ['Route', 'Origin', 'Destination', 'Current (mi)', 'Optimized (mi)', 'Load (tons)', 'Saved (mi)', 'Savings %']
    st.dataframe(display_routes, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Real-Time Fleet Dashboard")

    status_counts = fleet_df['status'].value_counts()
    fc1, fc2, fc3, fc4 = st.columns(4)
    fc1.metric("🟢 En Route", status_counts.get('En Route', 0))
    fc2.metric("🔵 Loading", status_counts.get('Loading', 0))
    fc3.metric("🟡 Idle", status_counts.get('Idle', 0))
    fc4.metric("🔴 Maintenance", status_counts.get('Maintenance', 0))

    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        fig_speed = px.histogram(
            fleet_df, x='avg_speed_mph', nbins=15,
            title='Fleet Speed Distribution (mph)',
            color_discrete_sequence=['#29B5E8']
        )
        fig_speed.update_layout(height=300, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_speed, use_container_width=True)
    with c2:
        fig_fuel = px.scatter(
            fleet_df, x='miles_today', y='fuel_efficiency_mpg',
            color='status', size='idle_time_pct',
            title='Fuel Efficiency vs. Miles Driven',
            color_discrete_sequence=['#29B5E8', '#11567F', '#FFB347', '#FF6B35']
        )
        fig_fuel.update_layout(height=300, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_fuel, use_container_width=True)

    st.markdown("**Vehicle Details**")
    st.dataframe(fleet_df, use_container_width=True, hide_index=True)

with tab3:
    st.subheader("Optimization Impact Analysis")

    total_current_miles = routes_df['distance_miles'].sum()
    total_optimized_miles = routes_df['optimized_distance'].sum()
    miles_saved = total_current_miles - total_optimized_miles

    total_current_fuel = routes_df['fuel_gallons'].sum()
    total_optimized_fuel = routes_df['optimized_fuel'].sum()
    fuel_saved = total_current_fuel - total_optimized_fuel

    time_saved = routes_df['current_time_hrs'].sum() - routes_df['optimized_time_hrs'].sum()

    sc1, sc2, sc3 = st.columns(3)
    sc1.metric("Miles Saved/Week", f"{miles_saved:,.0f} mi", f"-{(miles_saved/total_current_miles)*100:.1f}%")
    sc2.metric("Fuel Saved/Week", f"{fuel_saved:,.0f} gal", f"-{(fuel_saved/total_current_fuel)*100:.1f}%")
    sc3.metric("Time Saved/Week", f"{time_saved:,.1f} hrs", f"Across {len(routes_df)} routes")

    st.markdown("---")

    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    np.random.seed(200)
    before_costs = [np.random.uniform(85, 105) for _ in months]
    after_costs = [c * np.random.uniform(0.80, 0.88) for c in before_costs]

    fig_savings = go.Figure()
    fig_savings.add_trace(go.Bar(name='Before Optimization', x=months, y=before_costs,
                                 marker_color='#cccccc'))
    fig_savings.add_trace(go.Bar(name='After Optimization', x=months, y=after_costs,
                                 marker_color='#29B5E8'))
    fig_savings.update_layout(
        title='Monthly Logistics Costs ($K)',
        barmode='group', height=350,
        plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
        yaxis_title='Cost ($K)'
    )
    fig_savings.update_yaxes(gridcolor='#f0f0f0')
    st.plotly_chart(fig_savings, use_container_width=True)

    annual_savings = sum(b - a for b, a in zip(before_costs, after_costs))
    st.success(f"**Projected Annual Savings: ${annual_savings * 1000:,.0f}** from route optimization alone")
