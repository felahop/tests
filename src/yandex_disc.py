import requests
import json

def folder_creation(token, folder_name):

    params = {
        'path': f'{folder_name}'
    }
    headers = {
        'Authorization': f'OAuth {token}'
    }
    response = requests.put('https://cloud-api.yandex.net/v1/disk/resources', headers=headers, params=params)
    return response.status_code
