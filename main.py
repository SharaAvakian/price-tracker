import requests
from bs4 import BeautifulSoup
import lxml
import smtplib
from email.message import EmailMessage
import ssl
url = "https://appbrewery.github.io/instant_pot/"

r = requests.get(url, headers={"Accept-Language":"en-US"})
soup = BeautifulSoup(r.content, "lxml")
target = soup.find(class_="a-spacing-none a-text-left a-size-mini twisterSwatchPrice")
target_prince= float(target.text.strip().split("$")[1])
print(target_prince)
if target_prince < 100:
    sender_email = "your_email@gmail.com"
    receiver_email = "recipient_email@example.com"
    app_password = "your_16_character_app_password"
    subject = "Best deal for you Chosen item"
    body = "check out the item you decided to watch for the price to drop."
    msg = EmailMessage()
    msg.set_content(body)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = receiver_email
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(sender_email, app_password)
        server.send_message(msg)
    print("Email sent successfully!")