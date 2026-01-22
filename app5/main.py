import requests
from send_email import send_email

api_key = "0d186dc622b4458cbe4b3a80854f90cb"
topic = "tesla"
url = ("https://newsapi.org/v2/everything?"
       f"q={topic}&"
       "from=2025-07-03&to=2025-07-03&"
       "sortBy=popularity&"
       "apiKey=0d186dc622b4458cbe4b3a80854f90cb&"
       "language=en")

# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

message = """\
Subject: Your News Articles
"""

# Access the articles titles and descriptions
for article in content["articles"][:20]:
    if article["title"] is not None:
        message = f"""\
{message} 

Headline: {article['title']}
{article['description']}
{article['url']}
"""


send_email(message.encode('utf-8'))