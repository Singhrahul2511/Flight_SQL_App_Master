import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

class DB:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host=os.getenv("DB_HOST"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                database=os.getenv("DB_NAME")

            )
            self.mycursor = self.conn.cursor()
            print('✅ Database connection established')
        except Exception as e:
            self.conn = None
            self.mycursor = None
            print(f'❌ Connection error: {e}')

    def fetch_city_names(self):
        if not self.mycursor:
            return []
        self.mycursor.execute("""
            SELECT DISTINCT(Destination) FROM flight_dataset
            UNION
            SELECT DISTINCT(Source) FROM flight_dataset
        """)
        return [item[0] for item in self.mycursor.fetchall()]

    def fetch_all_flights(self, source, destination, airline=None, stops=None):
        if not self.mycursor:
            return []
        query = "SELECT Airline,Route,Dep_Time,Duration,Total_Stops,Price FROM flight_dataset WHERE Source = %s AND Destination = %s"
        values = [source, destination]
        if airline:
            query += " AND Airline = %s"
            values.append(airline)
        if stops:
            query += " AND Total_Stops = %s"
            values.append(stops)
        self.mycursor.execute(query, values)
        return self.mycursor.fetchall()

    def fetch_airline_summary(self):
        if not self.mycursor:
            return []
        self.mycursor.execute("""
            SELECT Airline, COUNT(*), AVG(Price), AVG(CHAR_LENGTH(Duration)) 
            FROM flight_dataset
            GROUP BY Airline
        """)
        return self.mycursor.fetchall()

    def busy_airport(self):
        if not self.mycursor:
            return []
        self.mycursor.execute("""
            SELECT t.Source, COUNT(*) FROM (
                SELECT Source FROM flight_dataset
                UNION ALL
                SELECT Destination AS Source FROM flight_dataset
            ) t GROUP BY t.Source ORDER BY COUNT(*) DESC
        """)
        return self.mycursor.fetchall()

    def daily_flight_counts(self):
        if not self.mycursor:
            return []
        self.mycursor.execute("""
            SELECT Date_of_Journey, COUNT(*) FROM flight_dataset GROUP BY Date_of_Journey
        """)
        return self.mycursor.fetchall()

    def route_heatmap(self):
        if not self.mycursor:
            return []
        self.mycursor.execute("""
            SELECT Source, Destination, COUNT(*) as Frequency 
            FROM flight_dataset 
            GROUP BY Source, Destination
        """)
        return self.mycursor.fetchall()

    def top_price_routes(self, ascending=True):
        if not self.mycursor:
            return []
        order = 'ASC' if ascending else 'DESC'
        self.mycursor.execute(f"""
            SELECT Source, Destination, Airline, AVG(Price) as AvgPrice 
            FROM flight_dataset 
            GROUP BY Source, Destination, Airline 
            ORDER BY AvgPrice {order}
            LIMIT 10
        """)
        return self.mycursor.fetchall()
