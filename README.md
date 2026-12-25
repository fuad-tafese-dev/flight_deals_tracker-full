# Flight Deals Tracker

This is a project I built while learning Python and working with APIs. The idea is simple: I keep a list of cities I want to visit in a Google Sheet, together with the price I am hoping to pay for each one. The script checks flight prices from Addis Ababa (ADD) and if it finds a round trip cheaper than my target price, it sends me an alert by SMS and email.

I used the Amadeus API to search for flights. That part took me a while to understand, especially getting the access token with OAuth. The destinations, target prices and the list of registered users all come from Google Sheets through Sheety, so I don't have to change the code when I want to add a new city. If a city in the sheet has no IATA code yet, the script looks it up and fills it in.

For each destination it first tries to find a direct flight, and if there is none it tries again allowing one stop. The search looks at departures between tomorrow and 180 days from now, with a stay of 7 to 28 nights. When a deal is found, Twilio sends the SMS and the email goes out through SMTP. There is also a small Flask app in `sheety_register_app/` where people can sign up with their name and email to join the club and receive the alerts.

The code is split into a few files inside `message_sender_app/`: `data_manager.py` talks to Sheety, `flight_search.py` talks to Amadeus, `flight_data.py` picks the cheapest flight from the results, and `notification_manager.py` sends the messages. `main.py` puts it all together.

## Running it

There is no requirements file in this repo, sorry about that. You need to install the packages yourself:

```
pip install requests python-dotenv twilio flask
```

Then you have to put your own keys at the top of `message_sender_app/main.py`. The names are `SHEETY_PRICES_ENDPOINT`, `SHEETY_USERS_ENDPOINT`, `AMADEUS_API_KEY`, `AMADEUS_API_SECRET`, `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_VIRTUAL_NUMBER`, `TWILIO_VERIFIED_NUMBER`, `SMTP_ADDRESS` and `SMTP_PASSWORD`. For the Flask app there are also `SHEETY_ENDPOINT`, `SHEETY_USERNAME` and `SHEETY_PASSWORD` in `sheety_register_app/main.py`. Please use your own credentials and don't commit real secrets like I almost did.

```
cd message_sender_app
python main.py
```

And for the registration page:

```
cd sheety_register_app
python main.py
```

One thing I still want to improve is moving the keys into a .env file instead of writing them in the code.

Fuad Tafese — github.com/fuad-tafese-dev
