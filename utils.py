import pandas as pd

def to_dataframe(data, columns):
    return pd.DataFrame(data, columns=columns)

def get_airline_summary_df(data):
    return pd.DataFrame(data, columns=["Airline", "Total Flights", "Avg Price", "Avg Duration Length"])

def get_route_heatmap_df(data):
    df = pd.DataFrame(data, columns=["Source", "Destination", "Frequency"])
    pivot_df = df.pivot(index="Source", columns="Destination", values="Frequency").fillna(0)
    return pivot_df

def get_price_route_df(data):
    return pd.DataFrame(data, columns=["Source", "Destination", "Airline", "Avg Price"])

def get_daily_trend_df(data):
    df = pd.DataFrame(data, columns=["Date", "Flight Count"])
    df["Date"] = pd.to_datetime(df["Date"], errors='coerce')
    return df.sort_values("Date")

def filter_flights(data, max_price=None, max_duration=None):
    df = pd.DataFrame(data, columns=["Airline", "Route", "Dep_Time", "Duration", "Total_Stops", "Price"])
    if max_price:
        df = df[df["Price"] <= max_price]
    return df
