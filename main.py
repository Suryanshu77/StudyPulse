import json
import time
from datetime import datetime, timedelta

DATA_FILE = "study_data.json"


def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"sessions": []}


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def format_seconds(seconds):
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    sec = seconds % 60
    return f"{hours}h {minutes}m {sec}s"


def add_session(data, subject, duration_seconds):
    session = {
        "subject": subject,
        "duration_seconds": duration_seconds,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "time": datetime.now().strftime("%H:%M:%S")
    }
    data["sessions"].append(session)
    save_data(data)


def start_study_timer(data):
    subject = input("\nEnter subject/topic: ").strip()
    if not subject:
        print(" Subject cannot be empty!")
        return

    print("\n Timer started! Press ENTER to stop...")
    start_time = time.time()
    input()
    end_time = time.time()

    duration = int(end_time - start_time)
    add_session(data, subject, duration)

    print(f"\n Session saved: {subject} → {format_seconds(duration)}")


def show_summary(data, days=1):
    if not data["sessions"]:
        print("\n No study sessions found yet.")
        return

    today = datetime.now().date()
    from_date = today - timedelta(days=days - 1)

    subject_totals = {}
    total_seconds = 0

    for s in data["sessions"]:
        session_date = datetime.strptime(s["date"], "%Y-%m-%d").date()
        if from_date <= session_date <= today:
            subject_totals[s["subject"]] = subject_totals.get(s["subject"], 0) + s["duration_seconds"]
            total_seconds += s["duration_seconds"]

    print("\n Study Summary")
    print("-" * 35)
    print(f" Last {days} day(s) | Total: {format_seconds(total_seconds)}\n")

    if not subject_totals:
        print(" No sessions in this range.")
        return

    for subject, secs in sorted(subject_totals.items(), key=lambda x: x[1], reverse=True):
        print(f" {subject:<20} → {format_seconds(secs)}")


def export_report(data):
    if not data["sessions"]:
        print("\n No data to export.")
        return

    filename = f"StudyPulse_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    total_seconds = sum(s["duration_seconds"] for s in data["sessions"])

    subject_totals = {}
    for s in data["sessions"]:
        subject_totals[s["subject"]] = subject_totals.get(s["subject"], 0) + s["duration_seconds"]

    with open(filename, "w") as f:
        f.write(" StudyPulse Report\n")
        f.write("=" * 40 + "\n")
        f.write(f"Generated on: {datetime.now()}\n\n")
        f.write(f"Total Study Time: {format_seconds(total_seconds)}\n\n")
        f.write("Subject-wise Breakdown:\n")
        f.write("-" * 40 + "\n")
        for subject, secs in sorted(subject_totals.items(), key=lambda x: x[1], reverse=True):
            f.write(f"{subject:<25} -> {format_seconds(secs)}\n")

        f.write("\nAll Sessions:\n")
        f.write("-" * 40 + "\n")
        for s in data["sessions"]:
            f.write(f"{s['date']} {s['time']} | {s['subject']} | {format_seconds(s['duration_seconds'])}\n")

    print(f"\n Report exported as: {filename}")


def main():
    data = load_data()

    while True:
        print("\n====== StudyPulse ======")

        print("1) Start Study Timer")
        print("2) Today's Summary")
        print("3) Last 7 Days Summary")
        print("4) Export Full Report")
        print("5) Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            start_study_timer(data)
        elif choice == "2":
            show_summary(data, days=1)
        elif choice == "3":
            show_summary(data, days=7)
        elif choice == "4":
            export_report(data)
        elif choice == "5":
            print("\n Bye! Keep studying bro ")
            break
        else:
            print(" Invalid choice! Try again.")


if __name__ == "__main__":
    main()
