#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
from flight_search import FlightSearch
from notification_manager import NotificationManager

# Configuration
SHEETY_TOKEN = "my_secret_token_123"
RAPIDAPI_KEY = "591f43a637msh3510aa58e990854p1fcd63jsna4e50bb31331"
TWILIO_ACCOUNT_SID = "AC5dc1526bb47d7e8d2e8529fad669fd12"
TWILIO_AUTH_TOKEN = "1ec3e0f6095bebd74e477a3279629a13"
TWILIO_PHONE_NUMBER = "+12565964039"
RECIPIENT_PHONE_NUMBER = "+251967820769"
sender_email = "mensurzubeyr87@gmail.com"
password = "oumw zcxq klbj jxcn"
bearer_token = "my_secret_#_1234"



# flight_search = FlightSearch(SHEETY_TOKEN, RAPIDAPI_KEY)
# notification_manager = NotificationManager(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER, RECIPIENT_PHONE_NUMBER)
#
# # Compare prices and get alerts
# price_alerts = flight_search.compare_prices()
#
# # Send notifications for each alert
# for alert in price_alerts:
#     message = (f"Low price alert! Only ${alert['cheapestPrice']} to fly from "
#                   f"Addis Ababa to {alert['city']}-{alert['iataCode']}, "
#                   f"which is ${alert['lowestPrice'] - alert['cheapestPrice']} cheaper than "
#                   f"the lowest price. Trip duration: {alert['tripDuration']} days.")
#     notification_manager.send_notification(message)

def main():
    # Initialize services
    flight_search = FlightSearch(SHEETY_TOKEN, RAPIDAPI_KEY)
    notification_manager = NotificationManager(
        TWILIO_ACCOUNT_SID,
        TWILIO_AUTH_TOKEN,
        TWILIO_PHONE_NUMBER,
        RECIPIENT_PHONE_NUMBER,
        sender_email,
        password
    )
    RECIPIENT_EMAILS = notification_manager.get_recipient_emails(bearer_token)
    # Compare prices and get alerts
    price_alerts = flight_search.compare_prices()

    # Send notifications for each alert
    for alert in price_alerts:
        message = (f"Low price alert! Only ${alert['cheapestPrice']} to fly to {alert['city']}-{alert['iataCode']} from {alert['Outbound Date']} to {alert['Inbound Date']}")
        notification_manager.send_notification(message)
        if RECIPIENT_EMAILS:
            # Send email notifications one by one
            email_subject = f"✈️ Low Price Alert to {alert['city']} ({alert['iataCode']})!"
            email_body = (f"Flight Deal Found!\n\n"
                        f"Destination: {alert['city']} ({alert['iataCode']})\n"
                        f"Price: ${alert['cheapestPrice']}\n"
                        f"Travel Dates: {alert['Outbound Date']} to {alert['Inbound Date']}\n\n"
                        f"Book now before the price increases!")

            notification_manager.send_emails(
                subject=email_subject,
                message=email_body,
                recipient_emails=RECIPIENT_EMAILS  # This will now process one by one
            )

if __name__ == "__main__":
    main()

