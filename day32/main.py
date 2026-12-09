import os
import smtplib
from dotenv import load_dotenv
import datetime as dt
import random
from pathlib import Path

BASE_DIR = Path(__file__).parent

load_dotenv()

now = dt.datetime.now()
weekday = now.weekday()

my_email = os.getenv("MY_EMAIL")
password = os.getenv("EMAIL_PASSWORD")
print(my_email, len(password or ""))   

if weekday == 0:
    with open(BASE_DIR / "quotes.txt", encoding="utf-8") as quote_file:
        all_quotes = quote_file.readlines()
    quote = random.choice(all_quotes).strip()
    print(quote)
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=my_email,
            msg=f"Subject:Monday Motivation\n\n{quote}"
        )
# with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
#     connection.starttls()
#     connection.login(user=my_email, password=password)
#     connection.sendmail(
#         from_addr=my_email,
#         to_addrs=my_email,
#         msg="Subject:Day 32 test\n\nhello",
#     )

# print("Email sent!")