import smtplib, ssl
import os

def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    username = "anything2552extra@gmail.com"
    password = os.getenv("PASSWORD") #zvqlwftmihdfqdum

    receiver = "anything2552extra@gmail.com"
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)
