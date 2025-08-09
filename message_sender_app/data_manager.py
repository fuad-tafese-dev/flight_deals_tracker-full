import requests

class DataManager:
    def __init__(self, token):
        # Attributes are encapsulated within the class
        self.endpoint = 'https://api.sheety.co/81a5e4dd4f52d720a6d48f81e653df05/flightPrice/sheet1'
        self.headers = {
            'Authorization': f'Bearer {token}'
        }

    def get_sheet_data(self):
        """Fetches data from the specified Sheety API endpoint."""
        try:
            # The method encapsulates the message_sender_app for the GET request
            response = requests.get(url=self.endpoint, headers=self.headers)
            response.raise_for_status()
            data = response.json()
            return data['sheet1']

        except requests.exceptions.RequestException as e:
            print(f"An error occurred: {e}")
            return None
