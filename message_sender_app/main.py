#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
from flight_search import FlightSearch
from notification_manager import NotificationManager

# Configuration
SHEETY_TOKEN = "key"
RAPIDAPI_KEY = "key"
TWILIO_ACCOUNT_SID = "key"
TWILIO_AUTH_TOKEN = "key"
TWILIO_PHONE_NUMBER = "key"
RECIPIENT_PHONE_NUMBER = "key"
sender_email = "key"
password = "key"
bearer_token = "key"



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


