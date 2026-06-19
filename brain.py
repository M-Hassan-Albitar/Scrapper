import requests
from selectorlib import Extractor


def get_webpage_content(url):
    response = requests.get(url)
    return response


def extract_content_file(yaml_file):
    extractor = Extractor.from_yaml_file(yaml_file)
    return extractor


def extract_content(file_extractor, response_webpage, yaml_css_selector):
    content = file_extractor.extract(response_webpage.text)[yaml_css_selector]
    return content


def db_cursor_table(db_connection, db_command):
    cursor = db_connection.cursor()
    cursor.execute(db_command)
    db_connection.commit()
    print("Data Added")
