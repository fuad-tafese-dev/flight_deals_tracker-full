✈️ Flight Deals Tracker & Club
A Python-powered flight monitoring system that tracks low-cost flight deals and automatically notifies a club of subscribers when prices drop below a specified threshold.

🚀 System Overview

The project is divided into two primary components:
sheety_register_app: A Flask web application that allows users to sign up with their name and email. These details are stored in a Google Sheet via the Sheety API.
flight_deals_tracker-full: The core logic engine that:
Retrieves target destinations and prices from Google Sheets.
Searches for the latest flight prices using the Flight Search API.
Compares current prices against the "lowest price" threshold.
Sends SMS and Email alerts to all registered members.

🛠️ Features

User Registration: Modern, responsive web form for joining the "Flight Deal Club."
Automated Price Checking: Searches for the cheapest flights to specific destinations.
Multi-Channel Notifications: * SMS: Real-time alerts via Twilio.
Email: Professional HTML-formatted flight deal summaries.
Data Persistence: Uses Google Sheets as a lightweight database via the Sheety API.

📋 Prerequisites

Python 3.x
API Accounts & Keys:
Sheety (Google Sheets integration)
RapidAPI / Flight Search API
Twilio Account (for SMS alerts)
An App Password for your Email (e.g., Gmail App Passwords)

⚙️ Installation & Setup 1. Clone the RepositoryBashgit clone https://github.com/yourusername/flight-deals-tracker.git
cd flight-deals-tracker
2. Environment VariablesTo keep your credentials secure, set the following environment variables (especially for the Flask app):BEARER_TOKEN: Your Sheety API Bearer token.3. ConfigurationIn the main.py file of the tracker, update the following keys:PythonSHEETY_TOKEN = "your_token"
RAPIDAPI_KEY = "your_key"
TWILIO_ACCOUNT_SID = "your_sid"
TWILIO_AUTH_TOKEN = "your_token"
# ... and other credential fields
🖥️ UsageRunning the Web Registration PortalThis allows users to join your "Flight Deal Club."Bashpython sheety_register_app.py
# The app will run on http://localhost:5000
Running the Tracker EngineThis should be run periodically (e.g., once a day) to check for deals.Bashpython main.py
📁 Project StructureFileDescriptionmain.pyThe entry point for the flight search and notification logic.sheety_register_app.pyFlask application with embedded CSS/HTML for user signup.flight_search.pyHandles API requests to find the cheapest flights.notification_manager.pyManages Twilio SMS and SMTP email delivery.data_manager.pyInterfaces with the Sheety API to read/write sheet data.

👤 Author

Fuad Tafese
Python & Full-Stack Developer
Flight Deals Tracker Project

