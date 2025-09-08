import requests
import configuration
import data

def post_new_user(user_body):
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                         json=user_body,
                         headers=data.headers)

def get_users_table():
    return requests.get(configuration.URL_SERVICE + configuration.USERS_TABLE_PATH)

def post_new_user(user_body):
    full_url = configuration.URL_SERVICE + configuration.CREATE_USER_PATH
    print(f"URL completa: {full_url}")
    print(f"Headers: {data.headers}")
    print(f"Body: {user_body}")

    response = requests.post(full_url, json=user_body, headers=data.headers)
    print(f"Status code: {response.status_code}")
    return response