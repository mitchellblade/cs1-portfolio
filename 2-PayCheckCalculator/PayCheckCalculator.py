#PayCheckCalculator.py


"""This program takes an employees hourly rate and hours worked this week,
 assuming time and a half after 40 hours a week,
and then the program results in the employees pay for the work week."""

hours1 = float(input("How many hours did you work this week?"))

hour_rate1 = float(input("What is your rate per hour?"))

if hours1 > 40:
    if hour_rate1 < 0:
        print("Error: You cannot enter a negative number.")
    if hour_rate1 >= 0:
        hours2 = hours1 - 40
        hour_rate2 = hour_rate1 * 1.5
        paycheck = float(hour_rate1 * 40 + hour_rate2 * hours2)
        print("Your paycheck before deductions will be:", "$", paycheck)

if hours1 <= 40:
    if hours1 < 0:
            print("Error: You cannot enter a negative number.")
    if hour_rate1 < 0:
        print("Error: You cannot enter a negative number.")
    if hour_rate1 > 0:
        if hours1 > 0:
            paycheck = hour_rate1 * hours1
            print("Your paycheck before deductions will be:", "$", paycheck)