# CLI student registration & study-plan summary card (Python mini-project)

print("====== AI ACADEMY REGISTRATION SYSTEM ======")

full_name = input("Enter your full name: ").strip()
city = input("Enter your city: ").strip()
goal = input("What is your future goal? ").strip()

try:
    weekly_hours = float(input("How many hours per week can you study? "))
except ValueError:
    print("Invalid input. Please enter a number for weekly hours.")
    raise SystemExit(1)

if weekly_hours < 0:
    print("Weekly study hours cannot be negative.")
else:
    # Assumes a 6-day study week (Monday - Saturday)
    daily_hours = round(weekly_hours / 6, 1)

    print("\n------ OFFICIAL STUDENT CARD ------")
    print(f"Student Name : {full_name.title()}")
    print(f"City         : {city.title()}")
    print(f"Future Goal  : {goal}")
    print(f"Daily Target : {daily_hours} hours/day (6-day week)")
