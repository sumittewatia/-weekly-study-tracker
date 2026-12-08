# Weekly Study Time Tracker

A Python console program to track weekly study sessions, analyze study time, and visualize results.

## Features
- Add study sessions (Day, Subject, Minutes)
- Save sessions to study_log.csv using StudySession class
- View saved sessions (data persists after restart)
- Analysis with NumPy and Pandas:
    - Total, Average, Longest Session
    - Total Minutes by Subject
    - Total Minutes by Day
- Charts with Matplotlib:
    - Bar Chart - Total Minutes by Subject
    - Line Chart - Total Minutes by Day

## Files
- study_tracker.py - Main program
- study_log.csv - Sample data (10 sessions)
- chart_by_subject.png - Bar chart
- chart_by_day.png - Line chart

## Setup
1. Install Python 3
2. Install required libraries:
   pip install pandas numpy matplotlib

## How to Run
1. Download this repository
2. Open terminal in project folder
3. Run:
   python study_tracker.py
4. Choose from menu:
      1. Add a session
      2. View saved sessions
      3. Show summary
      4. Display charts
      5. Run tests
      6. Exit

## Sample Data
Total Study Time: 585 minutes
Average Minutes per Session: 58.50 minutes
Longest Session: 120 minutes

Total by Subject:
- Python: 315 minutes
- Math: 135 minutes
- English: 135 minutes

Total by Day:
- Day 1: 105 minutes
- Day 2: 120 minutes
- Day 3: 105 minutes
- Day 4: 90 minutes
- Day 5: 165 minutes

## Test Results
- Test 1 - Valid Entry: Day 6, Python, 50 -> PASS, Session added
- Test 2 - Invalid Minutes: Day 2, Math, -10 -> PASS, Error message shown
- Test 3 - Missing CSV File: File deleted, program creates new sample CSV -> PASS

## Observations
1. Python has the highest total study time (315 minutes), showing more focus on Python compared to Math and English.
2. Day 5 has the highest study time (165 minutes), with a single longest session of 120 minutes in Python, showing study time increased towards the end of the week.
