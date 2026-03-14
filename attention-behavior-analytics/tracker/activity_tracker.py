import psutil
import pandas as pd
import time
from datetime import datetime
import os

# get project root folder
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_folder = os.path.join(base_dir, "data")
data_file = os.path.join(data_folder, "activity_log.csv")

# create data folder if it doesn't exist
os.makedirs(data_folder, exist_ok=True)

# create csv file if it doesn't exist
if not os.path.exists(data_file):
    df = pd.DataFrame(columns=["timestamp", "cpu_usage", "memory_usage"])
    df.to_csv(data_file, index=False)

print("Tracking system activity... Press CTRL+C to stop.")

while True:
    timestamp = datetime.now()
    cpu = psutil.cpu_percent()
    memory = psutil.virtual_memory().percent

    new_data = pd.DataFrame([{
        "timestamp": timestamp,
        "cpu_usage": cpu,
        "memory_usage": memory
    }])

    new_data.to_csv(data_file, mode='a', header=False, index=False)

    time.sleep(5)