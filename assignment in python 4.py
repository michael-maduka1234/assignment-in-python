print("\n" + "=" * 50)
print("       CONTACT DEDUPLICATOR ")
print("=" * 50)
raw_contacts = [
    "Tunde",
    "tunde ",         
    "Amaka",
    "Chidera",
    "CHIDERA",     
    "Blessing",
    "Emeka",
    "emeka",           
    "Segun",
    "Ngozi",
    "Kemi ",           
    "kemi",           
    "Fola",
    "Bola",
    "Bola",            
]

cleaned_set  = set()    
cleaned_list = []       
duplicates   = []       

for name in raw_contacts:
    clean = name.strip().lower()    

    if clean in cleaned_set:
        duplicates.append(name)     
    else:
        cleaned_set.add(clean)       
        cleaned_list.append(name.strip().title())  

print("  Cleaned contact list:")
for i, contact in enumerate(cleaned_list, 1):  
    print(f"    {i:2}. {contact}")

print(f"\n  Duplicates removed ({len(duplicates)}):")
for dup in duplicates:
    print(f"    - '{dup}'")
print("=" * 50)

