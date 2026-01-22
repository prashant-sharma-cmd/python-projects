import smtplib
from email.message import EmailMessage

PASSWORD = "wcygfamdkehfzwvw"
SENDER = "anything2552extra@gmail.com"
RECIPIENT = "anything2552extra@gmail.com"

def send_email(image_path):
    print("send_email function started")
    email_message = EmailMessage()
    email_message["Subject"] = "New Customer Showed Up!"
    email_message.set_content("Hey, we just saw a new customer come in!")

    with open(image_path, "rb") as file:
        content = file.read()
    email_message.add_attachment(content, maintype="image",
                                 subtype=image_path.split(".")[-1], )
    mail = smtplib.SMTP("smtp.gmail.com", 587)
    mail.ehlo()
    mail.starttls()
    mail.login(SENDER, PASSWORD)
    mail.sendmail(SENDER, RECIPIENT, email_message.as_string())
    mail.quit()
    print("send_email function ended")


if __name__ == "__main__":
    send_email("prog_concept/image.png")


