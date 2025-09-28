import json
import threading
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'company_data.json')
DATA_FILE = os.path.abspath(DATA_FILE)
_lock = threading.Lock()

def load_company_data():
    with _lock:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)

def save_company_data(data):
    with _lock:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)

json_Company_Data = load_company_data()
