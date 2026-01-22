import time
import requests
import selectorlib
import smtplib
import os
import ssl
import sqlite3


# "INSERT INTO events VALUES ('Tigers', 'Tiger City', '2083.01.29')"
# "SELECT * FROM events WHERE date='2088.10.15'"

URL = "https://programmer100.pythonanywhere.com/tours/"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/'
                  '537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}

sql_connection = sqlite3.connect("data.db")
cursor = sql_connection.cursor()

def scrape(url):
    """Scrap the page source from the URL"""
    response = requests.get(url, headers=HEADERS)
    source = response.text
    return source


def extract(source):
    """Extract the data from the source page"""
    extractor = selectorlib.Extractor.from_yaml_file("extract.yaml")
    value = extractor.extract(source)["tours"]
    return value


def send_email(message):
    sender = "anything2552extra@gmail.com"
    receiver = "anything2552extra@gmail.com"
    password = os.environ["PASSWORD"]
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as connection:
        connection.login(user=sender, password=password)
        connection.sendmail(sender, receiver, message)

    print("Email sent successfully!!")


def store(extract_result):
    row = extract_result.split(",")
    row = [item.strip() for item in row]
    local_cursor = sql_connection.cursor()
    local_cursor.execute("INSERT INTO events VALUES (?,?,?)", row)
    sql_connection.commit()


def read(tours):
    row = tours.split(",")
    row = [item.strip() for item in row]
    band, city, date = row
    cursor.execute("SELECT * FROM events WHERE band=? AND city=? AND date=?", (band, city, date))
    rows = cursor.fetchall()
    return rows



if __name__ == "__main__":
    while True:
        scraped = scrape(URL)
        extracted = extract(scraped)
        print(extracted)
        if extracted != "No upcoming tours":
            tour = read(extracted)
            if not tour:
                store(extracted)
                email = f"""\
Subject: New Concert just announced!!

Hey, new event: {extracted} was found
"""
                send_email(email)
                time.sleep(2)


