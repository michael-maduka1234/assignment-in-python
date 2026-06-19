dob = (14, 2, 2008)          
today = (15, 6, 2026)       
birth_day, birth_month, birth_year = dob
today_day, today_month, today_year = today

print("=" * 45)
print("          BIRTHDAY REPORT  ")
print("=" * 45)
print(f"Date of Birth:  {birth_day}/{birth_month}/{birth_year}")
print(f"Today:          {today_day}/{today_month}/{today_year}")
print()
def is_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False
def days_in_month(month, year):
    month_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if month == 2 and is_leap_year(year):
        return 29      
    return month_days[month]
def date_to_days(day, month, year):
    total = 0
    for y in range(1, year):
        if is_leap_year(y):
            total += 366
        else:
            total += 365
    for m in range(1, month):
        total += days_in_month(m, year)
    total += day

    return total
days_born  = date_to_days(birth_day, birth_month, birth_year)
days_today = date_to_days(today_day, today_month, today_year)
age_in_days = days_today - days_born

print(f" Days old:       {age_in_days:,} days")
def zeller_day(day, month, year):
    if month < 3:
        month += 12
        year  -= 1

    k = year % 100         
    j = year // 100        

    h = (day + (13 * (month + 1)) // 5 + k + k // 4 + j // 4 - 2 * j) % 7

    days_of_week = ["Saturday", "Sunday", "Monday", "Tuesday",
                    "Wednesday", "Thursday", "Friday"]
    return days_of_week[h]

birth_weekday = zeller_day(birth_day, birth_month, birth_year)
print(f"  Born on:        {birth_weekday}")
next_bday_year = today_year
next_bday_days = date_to_days(birth_day, birth_month, next_bday_year)
if next_bday_days <= days_today:
    next_bday_year += 1
    next_bday_days  = date_to_days(birth_day, birth_month, next_bday_year)

days_until_bday = next_bday_days - days_today

print(f" Next birthday:  {birth_day}/{birth_month}/{next_bday_year}  ({days_until_bday} days away!)")
print("=" * 45)