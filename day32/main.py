import os
import smtplib
from dotenv import load_dotenv
from datetime import datetime
import random
from pathlib import Path
import pandas 

BASE_DIR = Path(__file__).parent

load_dotenv()


my_email = os.getenv("MY_EMAIL")
password = os.getenv("EMAIL_PASSWORD")
print(my_email, len(password or ""))   

today = datetime.now()
today_tuple = (today.month, today.day)

data = pandas.read_csv(BASE_DIR / "birthdays.csv")

birthday_dict = {
    (data_row["month"], data_row["day"]): data_row for (index, data_row) in data.iterrows()
}
if today_tuple in birthday_dict:
    birthday_person = birthday_dict[today_tuple]
    file_path = BASE_DIR / "letter_templates" / f"letter_{random.randint(1,3)}.txt"
    with open(file_path) as letter_file:
        contents = letter_file.read()
        contents = contents.replace("[NAME]", birthday_person["name"])

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(my_email,password)
            connection.sendmail(
                from_addr=my_email,
                to_addrs=birthday_person["email"],
                msg=f"Subject:Happy Birthday!\n\n{contents}"
            )
