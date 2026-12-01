# ---------------------------------------------------------------
# Study Planner
# This program helps a student see how many free hours they have
# each day and how to spread the study time for every assignment
# or exam before it is due.
#
# The menu has 4 options:
#   1. Type the hours spent in class and on other responsibilities
#      to find out how many free hours are left in the day.
#   2. Log an assignment or exam (title, due date, hours needed).
#   3. View the plan: how many hours to study on each day.
#   4. Exit the program.
# ---------------------------------------------------------------

from datetime import date, timedelta # date gives us today's date, and timedelta lets us add days to a date.

sleep_hrs = 8 # Settings: hours of sleep per day.
study_weekdays =  {0, 1, 2, 3, 4} #Mon-Fri; can be changed to include weekends, and the days of the week we study on (0 = Monday ... 6 = Sunday).

# Turns the date the user types (like 12/05) into a real date.
# Gives back None if it is not a valid date.
def due_date_parse(text):  
    """Turning 'MM/DD' into a date in the current (or next) year. Return None if invalid."""
    today = date.today() #library call for the real date/time
    try:
        month, day = (int(p) for p in text.strip().split("/"))
        due = date(today.year, month, day)
        if due < today: #if already passed this year --> next year
            due = date(today.year + 1, month, day)
        return due
    except ValueError:
        return None

    # Splits the hours of ONE assignment across the days before it is due.
# Gives back (schedule, error_msg): if one has a value, the other is None.
def study_time_dist(hours_needed, due_date, daily_cap):
    """Divides hrs across days before deadline, returns (schedule, error_msg);
    when only one of them is None"""
    today = date.today()
    days_left = (due_date - today).days
    if days_left <= 0:
        return None, "The deadline has passed, or, it is today."
    study_days = []
    current_day = today

     # Walk day by day until the due date and keep only the days we are allowed to study.

    while current_day < due_date:
        if current_day.weekday() in study_weekdays:
            study_days.append(current_day)
        current_day += timedelta(days=1)

    if not study_days:
        return None, "There are not days before this deadline."

    # Hours per day = total hours / number of study days.
    # If that is more than the free hours the user has, it is not possible.
    per_day= hours_needed/len(study_days)
    if per_day > daily_cap:
        return None, (f"Needs {per_day:.1f} hrs/day but you only have"
                      f"{daily_cap:.1f} available. Start earlier or free up some time.")
    return {d.strftime("%a %m/%d"): round(per_day, 1) for d in study_days}, None

# Option 1. This part lets the user add the hours they spend in class and on responsibilities
# and finds how many free hours are left in the day.
def free_hrs_log():
    """Option 1: Hours in class and on responsibilities"""
    try:
        in_class = float(input("Hours spent in class per day: "))
        responsibility = float(input("Hours attending responsibilities a day: "))
    except ValueError:
            print("Error: Please enter numbers only.")
            return None
    free_hrs = 24 - sleep_hrs - in_class - responsibility
    if free_hrs <= 0:
        print("There are no free hours left in your day with your numbers!")
        return 0
    print(f"You have about {free_hrs:.1f} free hours per day.")
    return free_hrs

# Option 2. This part lets the user add an assignment or exam (title, due date, hours needed)
# and saves it in the assignments list.
def assignment_log(assignments):
    """Option 2: assigment title, due date (mm/dd), hours needed"""
    name = input("Assignment/Exam title: ").strip()
    due = due_date_parse(input("Due Date (MM/DD): "))
    if due is None:
        print("Invalid date. Please use a MM/DD format. Ex: 12/05.")
        return
    try:
        hours = float(input("Hours needed to complete: "))
        if hours <= 0:
            raise ValueError #find a different way
    except ValueError:
        print("Error: Please enter a positive number only.")
        return
    assignments.append({"name": name, "due": due, "hours": hours})
    print(f"Logged '{name}'.")

# Option 3. This part shows the study plan: the hours to study each day for every assignment.

def study_plan_overview(assignments, free_hrs):
    """Option 3: Look at all assignments/exams and the hrs needed to study per day."""
    if not assignments:
        print("Nothing has been logged.")
        return
    if free_hrs is None:
        print("Set your free hours first. (Option 1) ")
        return
    for a in sorted(assignments, key=lambda x: x["due"]): #find a different way to iterate here.
        print(f"\n{a['name']}, due {a['due']:%m/%d} ({a['hours']} hrs total)")
        schedule, error_msg = study_time_dist(a['hours'], a['due'], free_hrs)
        if error_msg:
            print(f" ! {error_msg}")
            continue
        for day, hrs in schedule.items():
            print(f" {day}: {hrs} hrs")
# Main part: shows the menu again and again and calls the function for the option the user picks.
def main():
    assignments, free_hours = [], None
    while True:
        print("\n --- Study Planner ---\n1. Free hours in day\n"
              "2. Log Assignment/Exam\n3. View Current study plan\n4. Exit")
        choice  = input("Choose options 1-4: ")
        if choice == "1":
            free_hours = free_hrs_log()
        elif choice == "2":
            assignment_log(assignments)
        elif choice == "3":
            study_plan_overview(assignments, free_hours)
        elif choice == "4":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid Choice. Please execute again.")

if __name__ == "__main__":
    main()
