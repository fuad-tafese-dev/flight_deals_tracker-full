#This class is responsible for structuring the flight data.
import requests
from data_manager import DataManager
from datetime import datetime


class FlightData:
    """Class that uses DataManager to get flight information."""

    def __init__(self, sheet_token, rapidapi_key):
        # We create an instance of DataManager inside this class
        self.endpoint = 'https://kiwi-com-cheap-flights.p.rapidapi.com/round-trip'
        self.headers = {
            "x-rapidapi-key": rapidapi_key,
	        "x-rapidapi-host": "kiwi-com-cheap-flights.p.rapidapi.com"
        }
        self.data_manager = DataManager(sheet_token).get_sheet_data()
        self.city_iata_code = [item['iataCode'] for item in self.data_manager]


    def get_flight_data(self):
        """Fetches data from kiwi-com-cheap-flights.p.rapidapi.com."""
        flight_data = []
        for iata_code in self.city_iata_code:

            querystring = {
                "source": "Country:ET",
                "destination": iata_code,
                "sortBy": "PRICE",
                "contentProviders": "KIWI",
                "limit": "1",
            }
            try:
                # The method encapsulates the message_sender_app for the GET request
                response = requests.get(url=self.endpoint, headers=self.headers, params=querystring)
                response.raise_for_status()
                data = response.json()
                # Extract the itinerary (assuming the first itinerary is the one we want)
                itinerary = data["itineraries"][0]

                # 1. Source City
                outbound_segments = itinerary["outbound"]["sectorSegments"]
                source_city = outbound_segments[0]["segment"]["source"]["station"]["city"]["name"]

                # 2. Destination (Final Destination, not stopover)
                destination_city = outbound_segments[-1]["segment"]["destination"]["station"]["city"]["name"]

                # 3. Cheapest Price
                cheapest_price = itinerary["price"]["amount"]

                # 4. Outbound Date (first flight's departure)
                outbound_date = outbound_segments[0]["segment"]["source"]["localTime"].split("T")[0]

                # 5. Inbound Date (first return flight's departure)
                inbound_segments = itinerary["inbound"]["sectorSegments"]
                inbound_date = inbound_segments[0]["segment"]["source"]["localTime"].split("T")[0]

                trip_duration = ((datetime.strptime(inbound_date, "%Y-%m-%d")) - (
                    datetime.strptime(outbound_date, "%Y-%m-%d"))).days

                each_flight_data = {
                    "iataCode": iata_code,
                    "Destination City" : destination_city,
                    "Cheapest Price": cheapest_price,
                    "Outbound Date": outbound_date,
                    "Inbound Date": inbound_date,
                    "Trip Duration": trip_duration
                }
                flight_data.append(each_flight_data)


            except requests.exceptions.RequestException as e:
                print(f"An error occurred: {e}")

        return flight_data