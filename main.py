from brain import *
from datetime import datetime
import sqlite3

DATA_URL = "http://programmer100.pythonanywhere.com/"
SELECTOR_FILE = "temp.yaml"
now = datetime.now().strftime("%y%m%d%H%M%S")
connection = sqlite3.connect('data.db')


def add_data(data_date, content):
    with open("data.txt", "a") as df:
        df.write(f"{data_date}, {content}" + "\n")
        print("Data added")


response = get_webpage_content(DATA_URL)

extractor = extract_content_file(SELECTOR_FILE)

temperature = extract_content(extractor, response, "temp")

add_db_data = f"INSERT INTO temperature VALUES ({now}, {temperature})"

# add_data(now, temperature)
db_cursor_table(connection, add_db_data)
# print(now)
