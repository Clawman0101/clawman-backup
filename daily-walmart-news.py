#!/usr/bin/env python3
"""
Daily Walmart News Emailer - PERSONAL STYLE
Looks like it's from a real person, not a bot
"""

import smtplib
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Config
RECIPIENTS = ["robertmora1914@gmail.com"]
SENDER_EMAIL = "Clawmanbot@gmail.com"
SENDER_PASSWORD = "pdpvpfskhquy dcht"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

def send_email(headlines, summaries):
    """Send a personal-looking email."""
    today = datetime.now().strftime("%A, %B %d")
    
    # Personal subject line
    subject = f"Your Walmart Update - {today}"
    
    body = f"""Hey!

Got your Walmart news update for {today}. Here's what's going on:

"""
    
    # Add each headline with summary
    for i, item in enumerate(summaries, 1):
        title = item.get('title', 'Walmart News')
        summary = item.get('summary', '')
        
        body += f"📰 {title}\n"
        body += f"   {summary}\n\n"
    
    if not summaries:
        body += """Couldn't grab the full headlines this morning. 
Check these quick links when you get a chance:
- finance.yahoo.com/quote/WMT
- reuters.com/companies/WMT

"""
    
    # Personal closing
    body += """Let me know if you want me to dig deeper on any of these!
    
Cheers!
"""

    # No bot signature!
    
    msg = MIMEMultipart()
    msg['From'] = "Clawman"  # Shows as sender name
    msg['To'] = ", ".join(RECIPIENTS)
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECIPIENTS, msg.as_string())
        server.quit()
        print(f"✅ Email sent!")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    # These would come from the news fetch
    summaries = []
    send_email([], summaries)
