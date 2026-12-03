from datetime import datetime

#1 Required Inputs
first_name = input("Enter student first name: ")
last_name = input("Enter student last name: ")
section = input("Enter section: ")
event_name = input("Enter event name: ")

event_year = int(input("Enter event year (e.g., 2026): "))
event_month = int(input("Enter event month (1-12): "))
event_day = int(input("Enter event day (1-31): "))

#2 Format Text
first_name = first_name.strip().title()
last_name = last_name.strip().title()
section = section.strip().upper()
event_name = event_name.strip().title()

full_name = first_name + " " + last_name

#3 Format Event Date
event_date = datetime(event_year, event_month, event_day)
formatted_date = event_date.strftime("%B %d, %Y")

#4 Display Output
print("\n===== SCHOOL EVENT REGISTRATION =====")
print("Full Name:", full_name)
print("Full Name (Uppercase):", full_name.upper())
print("Section:", section)
print("Event Name:", event_name)
print("Event Date:", formatted_date)

print("\n===== PROGRAM INFORMATION =====")
print("Language Used: Python")
print("String Methods Used: strip(), title(), upper()")
print("Date/Time Feature Used: datetime module and strftime()")