from brain import *
from datetime import datetime

DATA_URL = "http://programmer100.pythonanywhere.com/"
SELECTOR_FILE = "temp.yaml"
now = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")


def add_data(data_date, content):
    with open("data.txt", "a") as df:
        df.write(f"{data_date}, {content}" + "\n")
        print("Data added")


response = get_webpage_content(DATA_URL)

extractor = extract_content_file(SELECTOR_FILE)

temperature = extract_content(extractor, response, "temp")

add_data(now, temperature)
