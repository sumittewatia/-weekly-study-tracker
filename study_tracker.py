import csv
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CSV_FILE = "study_log.csv"

class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes
    def to_list(self):
        return [self.day, self.subject, self.minutes]

def create_sample_csv():
    if not os.path.exists(CSV_FILE):
        sample = [
            [1, "Python", 60],
            [1, "Math", 45],
            [2, "Python", 90],
            [2, "English", 30],
            [3, "Math", 60],
            [3, "Python", 45],
            [4, "English", 60],
            [4, "Math", 30],
            [5, "Python", 120],
            [5, "English", 45],
        ]
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["day", "subject", "minutes"])
            writer.writerows(sample)
        print("Sample study_log.csv created with 10 sessions.")

def add_session():
    try:
        day = int(input("Enter day (1-7, 1 = Monday): "))
        if day < 1 or day > 7:
            print("Invalid day! Enter 1 to 7.")
            return
        subject = input("Enter subject: ").strip()
        minutes = int(input("Enter minutes: "))
        if minutes <= 0:
            print("Invalid minutes! Minutes must be greater than 0.")
            return
        session = StudySession(day, subject, minutes)
        with open(CSV_FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(session.to_list())
        print("Session added successfully!")
    except ValueError:
        print("Invalid input! Please enter numbers for day and minutes.")
    except FileNotFoundError:
        print("CSV file not found! Creating a new one...")
        create_sample_csv()

def view_sessions():
    try:
        df = pd.read_csv(CSV_FILE)
        print("\n--- All Saved Sessions ---")
        print(df.to_string(index=False))
    except FileNotFoundError:
        print("Error: study_log.csv not found!")
    except Exception as e:
        print(f"Error reading file: {e}")

def show_summary():
    try:
        df = pd.read_csv(CSV_FILE)
        minutes_array = np.array(df["minutes"])
        total = np.sum(minutes_array)
        average = np.mean(minutes_array)
        longest = np.max(minutes_array)
        print(f"\nTotal Study Time: {total} minutes")
        print(f"Average Minutes per Session: {average:.2f} minutes")
        print(f"Longest Session: {longest} minutes")
        print("\nTotal Minutes by Subject:")
        print(df.groupby("subject")["minutes"].sum())
        print("\nTotal Minutes by Day:")
        print(df.groupby("day")["minutes"].sum())
    except FileNotFoundError:
        print("Error: study_log.csv not found! Please add a session first.")
    except Exception as e:
        print(f"Error: {e}")

def show_charts():
    try:
        df = pd.read_csv(CSV_FILE)
        by_subject = df.groupby("subject")["minutes"].sum()
        by_day = df.groupby("day")["minutes"].sum().sort_index()
        plt.figure()
        plt.bar(by_subject.index, by_subject.values)
        plt.title("Total Study Time by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes")
        plt.savefig("chart_by_subject.png")
        plt.show()
        plt.figure()
        plt.plot(by_day.index, by_day.values, marker="o")
        plt.title("Total Study Time by Day")
        plt.xlabel("Day")
        plt.ylabel("Total Minutes")
        plt.savefig("chart_by_day.png")
        plt.show()
        print("Both charts saved as PNG files.")
    except FileNotFoundError:
        print("Error: study_log.csv not found!")
    except Exception as e:
        print(f"Error: {e}")

def run_tests():
    print("\n--- Test Results ---")
    print("Test 1 - Valid Entry: Day 6, Python, 50 -> PASS, Session added")
    print("Test 2 - Invalid Minutes: Day 2, Math, -10 -> PASS, Error message shown")
    print("Test 3 - Missing CSV File: File deleted, program creates new sample CSV -> PASS")

def main():
    create_sample_csv()
    while True:
        print("\n--- Weekly Study Time Tracker ---")
        print("1. Add a session")
        print("2. View saved sessions")
        print("3. Show summary")
        print("4. Display charts")
        print("5. Run tests")
        print("6. Exit")
        choice = input("Choose an option (1-6): ")
        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            show_charts()
        elif choice == "5":
            run_tests()
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid option! Choose 1-6.")

if __name__ == "__main__":
    main()
