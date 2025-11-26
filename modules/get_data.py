import requests
import os

def get_raw(datafiles, destination_directory='data/00-raw/'):
    os.makedirs(destination_directory, exist_ok=True)
    for file_info in datafiles:
        url = file_info['url']
        filename = file_info['filename']
        filepath = os.path.join(destination_directory, filename)
        response = requests.get(url)
        with open(filepath, 'wb') as file:
            file.write(response.content)
