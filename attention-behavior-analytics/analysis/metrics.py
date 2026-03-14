import pandas as pd
import os

# locate project folder
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_file = os.path.join(base_dir, "data", "activity_log.csv")

df = pd.read_csv(data_file)

df["timestamp"] = pd.to_datetime(df["timestamp"])

# time difference
df["time_diff"] = df["timestamp"].diff().dt.total_seconds()

# activity classification
df["activity_type"] = df["cpu_usage"].apply(
    lambda x: "productive" if x > 10 else "idle"
)

# productive & idle time
productive_time = df[df["activity_type"] == "productive"]["time_diff"].sum()
idle_time = df[df["activity_type"] == "idle"]["time_diff"].sum()

focus_score = productive_time / (productive_time + idle_time)

# task switching
df["switch"] = df["activity_type"].shift() != df["activity_type"]
task_switches = df["switch"].sum()

# attention half-life (approximation)
attention_half_life = productive_time / 2

print("Focus Efficiency Index:", round(focus_score, 3))
print("Task Switching Count:", int(task_switches))
print("Attention Half-Life (seconds):", int(attention_half_life))