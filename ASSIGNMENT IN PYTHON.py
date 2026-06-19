
print("\n" + "=" * 50)
print("         VOWEL DNA TEST  🔬")
print("=" * 50)
 
full_name   = "maaduka michael akachukwu"          
mums_name   = "maduka chizoba nwanyisunday"           
street_name = "umuaka street"         
 

combined = full_name + mums_name + street_name
print(f"Combined string: '{combined}'")
 
no_spaces = combined.replace(" ", "")   
print(f" Total chars (no spaces): {len(no_spaces)}")
 
unique_letters = set(no_spaces.lower()) 
print(f"  Unique letters: {sorted(unique_letters)}")   
 

vowels = "aeiou"
vowel_count = 0
for char in no_spaces.lower():
    if char in vowels:
        vowel_count += 1
 
vowel_pct = (vowel_count / len(no_spaces)) * 100
print(f"  Vowel percentage: {vowel_pct:.1f}%")
 
letter_counts = {}
for char in no_spaces.lower():
    if char.isalpha():
        if char in letter_counts:
            letter_counts[char] += 1
        else:
            letter_counts[char] = 1
 
most_repeated = max(letter_counts, key=letter_counts.get)
print(f"  Most repeated letter: '{most_repeated}' ({letter_counts[most_repeated]} times)")

has_all_vowels = True
for v in "aeiou":
    if v not in no_spaces.lower():
        has_all_vowels = False
 
print(f" Contains all 5 vowels: {has_all_vowels}")
print("=" * 50)
 