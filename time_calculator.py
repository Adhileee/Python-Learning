"""Calculate the duration between two clock times."""

from datetime import datetime, timedelta


def run_time_calculator():
    print("\n--- WORKING-HOURS CALCULATOR ---")
    print("Enter times in 24-hour format, for example 09:30.")
    try:
        start_text = input("Start time: ").strip()
        end_text = input("End time: ").strip()
        start = datetime.strptime(start_text, "%H:%M")
        end = datetime.strptime(end_text, "%H:%M")

        if end < start:
            end += timedelta(days=1)

        minutes = int((end - start).total_seconds() // 60)
        hours, remaining_minutes = divmod(minutes, 60)

        break_text = input("Unpaid break in minutes (Enter for 0): ").strip()
        break_minutes = int(break_text) if break_text else 0
        if break_minutes < 0 or break_minutes > minutes:
            print("Break must be between 0 and the total duration.")
            return

        worked = minutes - break_minutes
        worked_hours, worked_minutes = divmod(worked, 60)
        print(f"Elapsed time: {hours} hour(s) {remaining_minutes} minute(s)")
        print(f"Working time: {worked_hours} hour(s) {worked_minutes} minute(s)")
    except ValueError:
        print("Invalid input. Use HH:MM and a whole number of break minutes.")
