# Weekly Study Time Tracker - Capstone Project
# Name: Sumit Tewatia

import matplotlib.pyplot as plt
from collections import defaultdict

# 10 Sample Sessions - 3 Subjects, 5 Days
sessions = [
    {"day": 1, "subject": "Python", "minutes": 45},
    {"day": 1, "subject": "Math", "minutes": 30},
    {"day": 2, "subject": "Python", "minutes": 60},
    {"day": 2, "subject": "English", "minutes": 40},
    {"day": 3, "subject": "Math", "minutes": 50},
    {"day": 3, "subject": "Python", "minutes": 35},
    {"day": 4, "subject": "English", "minutes": 45},
    {"day": 4, "subject": "Math", "minutes": 60},
    {"day": 5, "subject": "Python", "minutes": 50},
    {"day": 5, "subject": "English", "minutes": 30},
]

days_name = {1:"Monday", 2:"Tuesday", 3:"Wednesday", 4:"Thursday", 5:"Friday", 6:"Saturday", 7:"Sunday"}

def add_session():
    try:
        day = int(input("Day (1-7, 1=Monday): "))
        if day < 1 or day > 7:
            print("Day 1 se 7 ke beech hona chahiye!")
            return
        subject = input("Subject: ").strip().title()
        if not subject:
            print("Subject khali nahi ho sakta!")
            return
        minutes = int(input("Minutes: "))
        if minutes <= 0:
            print("Minutes 0 se zyada hone chahiye!")
            return
        sessions.append({"day": day, "subject": subject, "minutes": minutes})
        print("Session add ho gayi!")
    except ValueError:
        print("Sahi number daalo!")

def view_sessions():
    print("\n--- All Sessions ---")
    for s in sessions:
        print(f"{days_name[s['day']]} | {s['subject']} | {s['minutes']} min")

def show_summary():
    total = sum(s["minutes"] for s in sessions)
    print(f"\nTotal Study Time: {total} minutes")
    print("--- Per Subject ---")
    subj_total = defaultdict(int)
    for s in sessions:
        subj_total[s["subject"]] += s["minutes"]
    for subj, mins in subj_total.items():
        print(f"{subj}: {mins} min")
    print("--- Per Day ---")
    day_total = defaultdict(int)
    for s in sessions:
        day_total[s["day"]] += s["minutes"]
    for d in sorted(day_total):
        print(f"{days_name[d]}: {day_total[d]} min")

def show_charts():
    subj_total = defaultdict(int)
    day_total = defaultdict(int)
    for s in sessions:
        subj_total[s["subject"]] += s["minutes"]
        day_total[days_name[s["day"]]] += s["minutes"]

    plt.figure(figsize=(10,4))
    plt.subplot(1,2,1)
    plt.bar(subj_total.keys(), subj_total.values())
    plt.title("Time per Subject")
    plt.ylabel("Minutes")

    plt.subplot(1,2,2)
    plt.bar(day_total.keys(), day_total.values())
    plt.title("Time per Day")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.show()

def main():
    while True:
        print("\n===== Weekly Study Time Tracker =====")
        print("1. Add Session")
        print("2. View Sessions")
        print("3. Summary")
        print("4. Charts")
        print("5. Exit")
        choice = input("Choose (1-5): ")
        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            show_charts()
        elif choice == "5":
            print("Bye! Keep studying!")
            break
        else:
            print("Sahi option chuno 1-5!")

if __name__ == "__main__":
    main()