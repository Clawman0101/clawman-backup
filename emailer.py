#!/usr/bin/env python3
"""
Email Sender Bot - Send emails via Gmail SMTP with attachments
Usage: python3 emailer.py --to "recipient@example.com" --subject "Subject" --body "Message" --attach file.pdf
"""

import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import argparse

# Configuration
SENDER_EMAIL = "Clawmanbot@gmail.com"
SENDER_PASSWORD = "pdpvpfskhquy dcht"  # App password

# Default recipients
DEFAULT_TO = ["robertmora1914@gmail.com"]

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587


def send_email(to_emails, subject, body, html_body=None, attachments=None):
    """Send an email via Gmail SMTP."""
    
    msg = MIMEMultipart('alternative')
    msg['From'] = SENDER_EMAIL
    msg['To'] = ", ".join(to_emails)
    msg['Subject'] = subject
    
    # Plain text part
    text_part = MIMEText(body, 'plain')
    msg.attach(text_part)
    
    # HTML part (if provided)
    if html_body:
        html_part = MIMEText(html_body, 'html')
        msg.attach(html_part)
    
    # Attachments
    if attachments:
        for file_path in attachments:
            if os.path.exists(file_path):
                with open(file_path, 'rb') as f:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(f.read())
                encoders.encode_base64(part)
                filename = os.path.basename(file_path)
                part.add_header('Content-Disposition', f'attachment; filename={filename}')
                msg.attach(part)
                print(f"  Attached: {filename}")
    
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, to_emails, msg.as_string())
        server.quit()
        print(f"Email sent to {', '.join(to_emails)}")
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description="Clawman Email Bot")
    parser.add_argument("--to", nargs="+", default=DEFAULT_TO, help="Recipient email(s)")
    parser.add_argument("--subject", default="Update from Clawman Bot", help="Email subject")
    parser.add_argument("--body", default="Hello! This is a test from Clawman Bot.", help="Email body")
    parser.add_argument("--attach", nargs="+", help="Files to attach")
    
    args = parser.parse_args()
    
    body = args.body
    if args.attach:
        body += "\n\nPlease find the attached file(s)."
    
    send_email(args.to, args.subject, body, attachments=args.attach)


if __name__ == "__main__":
    main()
