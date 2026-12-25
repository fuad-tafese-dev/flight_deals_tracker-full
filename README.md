# Flight Deals Tracker

A Python flight-deals tracker that checks round-trip fares from Addis Ababa (ADD) to a list of destinations stored in Google Sheets (via Sheety), compares each fare with a target "lowest price" for that destination, and alerts club members by SMS (Twilio) and email (SMTP) when a fare drops below the target. A small Flask web app lets people register for the club with their name and email.

## Features
- Reads destinations, IATA codes, target prices, and registered users from Google Sheets through the Sheety API, filling in missing IATA codes automatically
- Searches round-trip flights with the Amadeus Flight Offers Search API (non-stop first, then with up to one stop), departing 1–180 days ahead with a 7–28 night stay
- Picks the cheapest offer per destination and compares it with the stored target price
- Sends an SMS alert via Twilio and an email alert via SMTP to every registered user when a deal is found, including price, route, dates, and stop-over city if any
- Flask registration page (`sheety_register_app/`) that validates name/email and adds new members to the sheet

## Tech stack
- Python (`requests`, `python-dotenv`, `twilio`, `smtplib`)
- Amadeus Flight Offers API (OAuth2 client credentials)
- Sheety API (Google Sheets as the data store)
- Twilio (SMS) and SMTP (email)
- Flask + HTML/CSS for the registration app

## How it works
1. `message_sender_app/data_manager.py` loads destinations and users from Sheety.
2. `message_sender_app/flight_search.py` gets an Amadeus access token, resolves city IATA codes, and searches flight offers.
3. `message_sender_app/flight_data.py` extracts the cheapest flight from the API response.
4. `message_sender_app/main.py` compares prices with targets and, for deals, calls `message_sender_app/notification_manager.py` to send SMS and email alerts.
5. `sheety_register_app/main.py` serves the sign-up form and writes new members to the users sheet.

## Setup and run
There is no `requirements.txt` in this repository; install the packages the code imports:

```bash
git clone https://github.com/fuad-tafese-dev/flight_deals_tracker-full.git
cd flight_deals_tracker-full
pip install requests python-dotenv twilio flask
```

Set the configuration values at the top of `message_sender_app/main.py` (names only — use your own credentials and never commit real secrets): `SHEETY_PRICES_ENDPOINT`, `SHEETY_USERS_ENDPOINT`, `AMADEUS_API_KEY`, `AMADEUS_API_SECRET`, `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_VIRTUAL_NUMBER`, `TWILIO_VERIFIED_NUMBER`, `SMTP_ADDRESS`, and `SMTP_PASSWORD`. For the registration app, set `SHEETY_ENDPOINT`, `SHEETY_USERNAME`, and `SHEETY_PASSWORD` in `sheety_register_app/main.py`.

Run the tracker:

```bash
cd message_sender_app
python main.py
```

Run the registration web app:

```bash
cd sheety_register_app
python main.py
```

## Author
Fuad Tafese — github.com/fuad-tafese-dev
