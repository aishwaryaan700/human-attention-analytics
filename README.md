# Human Attention & Digital Distraction Analytics System

## Overview

The **Human Attention & Digital Distraction Analytics System** is a behavioral data analytics project designed to study how digital activity impacts human attention and productivity.

The system collects real-time system usage data and analyzes behavioral patterns such as focus duration, task switching frequency, and digital distraction trends. Using custom-designed metrics, the project quantifies how efficiently a user maintains attention during digital work sessions.

This project demonstrates how data analytics can be applied to understand human–computer interaction and productivity behavior.

---

## Key Objectives

* Track real-time digital activity on a system
* Generate behavioral datasets from actual user activity
* Analyze attention patterns and productivity cycles
* Identify distraction triggers and task switching behavior
* Visualize insights using an interactive dashboard

---

## Features

* Real-time system activity tracking
* Behavioral dataset generation
* Focus Efficiency Index calculation
* Task Switching Detection
* Attention Half-Life estimation
* Interactive analytics dashboard using Streamlit

---

## Behavioral Metrics

### Focus Efficiency Index

Measures how efficiently a user maintains focus during a session.

Focus Efficiency Index = Productive Time / (Productive Time + Idle Time)

---

### Task Switching Count

Tracks how frequently the user switches between productive and idle states.

Frequent switching may indicate reduced attention stability.

---

### Attention Half-Life

Estimates the time it takes for user attention to decrease by half due to interruptions or distractions.

---

## Tech Stack

Python
Pandas
NumPy
Psutil
Streamlit
Matplotlib

---

## Project Structure

attention-behavior-analytics

data/
Stores collected activity logs

tracker/
Real-time activity tracking scripts

analysis/
Behavioral analytics and metric calculations

dashboard/
Streamlit dashboard for data visualization

notebooks/
Exploratory analysis notebooks

README.md
Project documentation

---

## Dashboard

The Streamlit dashboard provides:

* CPU activity trends
* Memory usage patterns
* Focus efficiency metrics
* Task switching analytics
* Behavioral activity dataset visualization

---

## How to Run the Project

1. Install dependencies

pip install pandas numpy matplotlib seaborn streamlit psutil

2. Run the activity tracker

python tracker/activity_tracker.py

3. Run the analytics dashboard

python -m streamlit run dashboard/dashboard.py

---

## Future Improvements

* Browser tab tracking
* Application-level activity detection
* Website distraction analysis
* Machine learning model to predict distraction
* Productivity recommendation system

---

## Project Impact

This project demonstrates how behavioral analytics can be used to understand digital productivity patterns and human attention dynamics. It showcases skills in data collection, analytics, behavioral metric design, and dashboard visualization.

---

## Author

Aishwarya
Computer Science Engineering Student
