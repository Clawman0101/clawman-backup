#!/usr/bin/env python3
"""
Daily Walmart News Emailer -接收 headlines and email them
Usage: python3 email_walmart.py "Headline 1" "Headline 2" "Headline 3"
"""

import smtplib
import sys
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Config
RECIPIENTS = ["robertmora1914@gmail.com"]
SENDER_EMAIL = "Clawmanbot@gmail.com"
SENDER_PASSWORD = "pdpvpfskhquy dcht"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

def send_email(headlines):
    """Send email with headlines."""
    today = datetime.now().strftime("%A, %B %d")
    subject = f"Your Walmart Update - {today}"
    
    body = "Hey!\n\nGot your Walmart news update for " + today + ". Here's what's going on:\n\n"
    
    for i, item in enumerate(headlines, 1):
        body += f"📰 {item}\n\n"
    
    if not headlines:
        body += "No specific headlines today. Check the links below when you get a chance.\n\n"
    
    body += """Check these for more:
- finance.yahoo.com/quote/WMT
- reuters.com/companies/WMT

Let me know if you want me to dig deeper on any of these!

Cheers!
"""
    
    msg = MIMEMultipart()
    msg['From'] = 'Clawman'
    msg['To'] = ", ".join(RECIPIENTS)
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECIPIENTS, msg.as_string())
        server.quit()
        print("Email sent!")
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    # Get headlines from command line arguments
    headlines = sys.argv[1:] if len(sys.argv) > 1 else []
    send_email(headlines)
