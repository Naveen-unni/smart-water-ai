# iot/send_data.py
import requests
import random
import time

# Backend URL
URL = "http://127.0.0.1:5000/analyze"

def generate_sensor_data():
    """
    Simulate sensor readings for water quality.
    """
    data = {
        "turbidity": round(random.uniform(0, 10), 2),   # NTU
        "chlorine": round(random.uniform(0, 1), 2),     # mg/L
        "coliform": random.choice([True, False]),
        "pH": round(random.uniform(6.5, 8.5), 2)
    }
    return data

def send_data():
    data = generate_sensor_data()
    print("Sending data:", data)
    try:
        response = requests.post(URL, json=data)
        print("AI Response:", response.json())
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    while True:
        send_data()
        time.sleep(10)  # send every 10 seconds (you can adjust)
