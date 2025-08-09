from flight_data import FlightData
from data_manager import DataManager


class FlightSearch:
    def __init__(self, sheet_token, rapidapi_key):
        self.sheet_data = DataManager(sheet_token).get_sheet_data()
        self.flight_data = FlightData(sheet_token, rapidapi_key).get_flight_data()

    def compare_prices(self):
        """Compares sheet prices with flight search prices"""
        alerts = []

        for sheet_item in self.sheet_data:
            for flight_item in self.flight_data:
                if sheet_item['iataCode'] == flight_item['iataCode']:
                    if (int(flight_item['Cheapest Price']) < sheet_item['lowestPrice'] and
                            int(flight_item['Trip Duration']) > 10):
                        alert = {
                            'city': sheet_item['city'],
                            'iataCode': sheet_item['iataCode'],
                            'lowestPrice': sheet_item['lowestPrice'],
                            'cheapestPrice': flight_item['Cheapest Price'],
                            'Outbound Date': flight_item['Outbound Date'],
                            'Inbound Date': flight_item['Inbound Date'],
                            'tripDuration': flight_item['Trip Duration']
                        }
                        alerts.append(alert)
        return alerts  