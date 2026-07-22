import os
from twilio.rest import Client

# Set these in your environment before running the script.
account_sid = os.getenv("TWILIO_ACCOUNT_SID", "your_account_sid")
auth_token = os.getenv("TWILIO_AUTH_TOKEN", "your_auth_token")

client = Client(account_sid, auth_token)

def send(msg):

    if msg is None or msg.strip() == "":
        print("Empty message. Not sending SMS.")
        return

    try:
        message = client.messages.create(
            body=str(msg),
            from_="+12285675042",   # Your Twilio number
            to="+917904406820"      # Your phone number
        )
        print("SMS Sent Successfully! SID:", message.sid)

    except Exception as e:
        print("SMS Sending Failed:", e)
