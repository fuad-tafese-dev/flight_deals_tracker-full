import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from twilio.rest import Client


class NotificationManager:
    def __init__(self,
                 twilio_account_sid=None,
                 twilio_auth_token=None,
                 twilio_phone_number=None,
                 recipient_phone_number=None,
                 email_sender=None,
                 email_password=None,
                 smtp_server="smtp.gmail.com",
                 smtp_port=587):

        # SMS/Twilio configuration
        if all([twilio_account_sid, twilio_auth_token, twilio_phone_number, recipient_phone_number]):
            self.client = Client(twilio_account_sid, twilio_auth_token)
            self.twilio_phone_number = twilio_phone_number
            self.recipient_phone_number = recipient_phone_number

        # Email configuration
        self.email_sender = email_sender
        self.email_password = email_password
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port

    def send_notification(self, message):
        """Sends SMS notification using Twilio"""
        if hasattr(self, 'client'):
            try:
                message = self.client.messages.create(
                    body=message,
                    from_=self.twilio_phone_number,
                    to=self.recipient_phone_number
                )
                print(f"SMS notification sent: {message.sid}")
            except Exception as e:
                print(f"Failed to send SMS notification: {e}")


    def get_recipient_emails(self, sheety_token):
        """Fetch recipient emails from Google Sheet using Sheety API"""
        url = "https://api.sheety.co/81a5e4dd4f52d720a6d48f81e653df05/userList/sheet1"
        headers = {
            "Authorization": f"Bearer {sheety_token}",
            "Content-Type": "application/json"
        }

        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            data = response.json()
            return [user["email"] for user in data.get("sheet1", []) if user.get("email")]
        except requests.exceptions.RequestException as e:
            print(f"Error fetching emails from Sheety: {e}")
            return []

    def send_emails(self, subject, message, recipient_emails):
        """Sends email notifications to multiple recipients one by one"""
        if not self.email_sender or not self.email_password:
            print("Email not configured - skipping email notification")
            return

        if isinstance(recipient_emails, str):
            recipient_emails = [recipient_emails]  # Convert single email to list

        successful_sends = 0

        for email in recipient_emails:
            try:
                # Create new message container for each recipient
                msg = MIMEMultipart()
                msg['From'] = self.email_sender
                msg['To'] = email  # Only one recipient in the To field
                msg['Subject'] = subject

                # Add message body
                msg.attach(MIMEText(message, 'plain'))

                # Connect to SMTP server and send email
                with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                    server.starttls()
                    server.login(self.email_sender, self.email_password)
                    server.sendmail(
                        self.email_sender,
                        email,  # Send to just this recipient
                        msg.as_string()
                    )
                print(f"Email successfully sent to {email}")
                successful_sends += 1

                # Small delay between emails to avoid rate limiting
                import time
                time.sleep(1)

            except Exception as e:
                print(f"Failed to send email to {email}: {e}")

        print(f"Total emails sent: {successful_sends}/{len(recipient_emails)}")