import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from dbhelper import DB
import utils as ut

st.set_page_config(page_title="Flight Analytics Dashboard", layout="wide")
db = DB()

st.sidebar.image("https://files.codingninjas.in/article_images/airline-dataset-analysis-in-big-data-0-1693662068.webp", width=100)
st.sidebar.title("Flight Analytics")

# Main menu selection
menu = st.sidebar.radio("Choose Analysis", [
    "Overview",
    "Search Flights",
    "Airline Summary",
    "Route Heatmap",
    "Top Routes",
    "Flight Trends",
    "Download Data"
])

if menu == "Overview":
    st.title("📊 Flight Analytics Overview")
    st.markdown("This dashboard allows you to explore insights from Indian flight data.")

    city_data = db.busy_airport()
    city_df = ut.to_dataframe(city_data, ["City", "Flight Count"])
    st.subheader("✈️ Busiest Cities by Total Flights (Source + Destination)")
    st.plotly_chart(
        px.bar(city_df, x="City", y="Flight Count", title="Busy Airports", color="Flight Count"),
        use_container_width=True
    )

elif menu == "Search Flights":
    st.title("🔍 Search Flights")
    city = db.fetch_city_names()

    col1, col2 = st.columns(2)
    with col1:
        source = st.selectbox("Source", sorted(city))
    with col2:
        destination = st.selectbox("Destination", sorted(city))

    airline = st.selectbox("Airline (optional)", ["All"] + sorted(set([row[0] for row in db.fetch_airline_summary()])))
    stops = st.selectbox("Stops (optional)", ["All", "non-stop", "1 stop", "2 stops", "3 stops"])

    if st.button("Search"):
        flt_data = db.fetch_all_flights(
            source, destination,
            None if airline == "All" else airline,
            None if stops == "All" else stops
        )
        df = ut.to_dataframe(flt_data, ["Airline", "Route", "Dep_Time", "Duration", "Total_Stops", "Price"])
        st.dataframe(df, use_container_width=True)

elif menu == "Airline Summary":
    st.title("📌 Airline Comparison")
    data = db.fetch_airline_summary()
    df = ut.get_airline_summary_df(data)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Total Flights by Airline")
        st.plotly_chart(px.bar(df, x="Airline", y="Total Flights", color="Total Flights"), use_container_width=True)
    with col2:
        st.subheader("Average Price by Airline")
        st.plotly_chart(px.bar(df, x="Airline", y="Avg Price", color="Avg Price"), use_container_width=True)

elif menu == "Route Heatmap":
    st.title("🗺️ Route Heatmap")
    heat_data = db.route_heatmap()
    heat_df = ut.get_route_heatmap_df(heat_data)

    st.subheader("Flight Frequency by Route")
    fig = px.imshow(heat_df, labels=dict(x="Destination", y="Source", color="Frequency"), aspect="auto")
    st.plotly_chart(fig, use_container_width=True)

elif menu == "Top Routes":
    st.title("💸 Top Routes by Price")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Cheapest Routes")
        cheap = db.top_price_routes(ascending=True)
        cheap_df = ut.get_price_route_df(cheap)
        st.dataframe(cheap_df)

    with col2:
        st.markdown("#### Most Expensive Routes")
        exp = db.top_price_routes(ascending=False)
        exp_df = ut.get_price_route_df(exp)
        st.dataframe(exp_df)

elif menu == "Flight Trends":
    st.title("📅 Daily Flight Trends")
    date_data = db.daily_flight_counts()
    trend_df = ut.get_daily_trend_df(date_data)
    st.line_chart(trend_df.set_index("Date"), use_container_width=True)

elif menu == "Download Data":
    st.title("📥 Download Flight Data")
    city = db.fetch_city_names()
    source = st.selectbox("Source", sorted(city))
    destination = st.selectbox("Destination", sorted(city))

    if st.button("Get Data"):
        data = db.fetch_all_flights(source, destination)
        df = ut.to_dataframe(data, ["Airline", "Route", "Dep_Time", "Duration", "Total_Stops", "Price"])
        st.dataframe(df)
        st.download_button("Download as CSV", df.to_csv(index=False), file_name="flights_filtered.csv")

st.markdown("---")
st.markdown("Made with ❤️ by Rahul | © 2025")
