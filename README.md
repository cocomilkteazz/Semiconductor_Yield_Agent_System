# Semiconductor Yield & Anomaly Diagnosis Agent System

## Project Overview
This system is an AI-driven solution for semiconductor packaging yield improvement. It utilizes a Multi-Agent architecture to automate the "Data Collection -> Anomaly Detection -> Root Cause Inference -> Visualization" pipeline.

## Core Components
- **Data Perception Agent**: Monitors equipment FTP servers, downloads raw logs, and parses them into structured SQL data.
- **Reasoning Agent**: Analyzes yield trends and correlates failures with equipment sensor deviations (Temperature, Pressure, etc.).
- **Andon Dashboard**: A Django-based real-time dashboard utilizing CSS Grid for visual equipment status reporting.

## Tech Stack
- Backend: Python 3.10 / Django 2.2.5
- Database: MySQL / Oracle (Compatible)
- Frontend: HTML5 / CSS Grid (Modern Dashboard)
- Logic: Multi-threading for log parsing, Rule-based & Statistical Inference.

## Installation
1. Install dependencies: `pip install -r requirements.txt`
2. Run migrations: `python webapp/manage.py migrate`
3. Start the dashboard: `python webapp/manage.py runserver`
4. Run the data agent: `python agents/data_agent.py`
