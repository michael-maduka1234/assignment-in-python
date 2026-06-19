import datetime  
current_year = 2026
street = [
    ("Unity House",       "Residential",  1985),
    ("Kemi's Kitchen",    "Restaurant",   2003),
    ("First Bank Branch", "Bank",         1972),
    ("Green Mall",        "Shopping",     2010),
    ("St. Peters Church", "Religious",    1960),
    ("Eko Filling Station","Petrol Station", 2015),
    ("Lagos Polytechnic", "Education",    1998),
    ("New Era Hotel",     "Hotel",        2021),
]

print("=" * 50)
print("          STREET REPORT  ")
print("=" * 50)
oldest = street[0]              
for building in street:
    if building[2] < oldest[2]:     
        oldest = building           

print(f"  Oldest building: {oldest[0]} ({oldest[2]})")
types_set = set()                  
for building in street:
    types_set.add(building[1])       

print(f" Unique types:    {types_set}")
new_buildings = []                  
for building in street:
    if building[2] > 2000:
        new_buildings.append(building[0])   
print(f" Built after 2000: {new_buildings}")
total_age = 0
for building in street:
    age = current_year - building[2]
    total_age += age

average_age = total_age / len(street)
print(f" Average age:     {average_age:.1f} years")
print("=" * 50)
