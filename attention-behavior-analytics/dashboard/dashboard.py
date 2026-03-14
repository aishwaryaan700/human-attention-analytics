import streamlit as st
import pandas as pd
import os

# locate project folder
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_file = os.path.join(base_dir, "data", "activity_log.csv")

df = pd.read_csv(data_file)
df["timestamp"] = pd.to_datetime(df["timestamp"])

# calculate metrics
df["time_diff"] = df["timestamp"].diff().dt.total_seconds()

df["activity_type"] = df["cpu_usage"].apply(
    lambda x: "productive" if x > 10 else "idle"
)

productive_time = df[df["activity_type"] == "productive"]["time_diff"].sum()
idle_time = df[df["activity_type"] == "idle"]["time_diff"].sum()

focus_score = productive_time / (productive_time + idle_time)

df["switch"] = df["activity_type"].shift() != df["activity_type"]
task_switches = df["switch"].sum()

attention_half_life = productive_time / 2

# dashboard title
st.title("Human Attention & Digital Distraction Analytics")

# metrics display
col1, col2, col3 = st.columns(3)

col1.metric("Focus Efficiency Index", round(focus_score, 2))
col2.metric("Task Switches", int(task_switches))
col3.metric("Attention Half-Life (sec)", int(attention_half_life))

# charts
st.subheader("CPU Usage Over Time")
st.line_chart(df.set_index("timestamp")["cpu_usage"])

st.subheader("Memory Usage Over Time")
st.line_chart(df.set_index("timestamp")["memory_usage"])

st.subheader("Activity Dataset")
st.dataframe(df)