import requests
import os
import time
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_API_KEY = os.getenv('SUPABASE_API_KEY')
TABLE_NAME = os.getenv('TABLE_NAME')

load_dotenv()

def keep_alive():
    headers = {
        'apikey': SUPABASE_API_KEY,
        'Authorization': f'Bearer {SUPABASE_API_KEY}',
        'Content-Type': 'application/json'
    }
    url = f"{SUPABASE_URL}/rest/v1/{TABLE_NAME}?select=*&limit=1"
    response = requests.get(url, headers=headers)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open('/home/ghamaris/logs/keep_alive.log', 'a') as log:
        if response.status_code == 200:
            log.write(f"{timestamp} - Ping exitoso\n")
        else:
            log.write(f"{timestamp} - Error {response.status_code}: {response.text}\n")

if __name__ == "__main__":

    while True:
        keep_alive()
        time.sleep(60)