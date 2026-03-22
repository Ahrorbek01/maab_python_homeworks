# ============================================
# NUMBER DATA TYPE SOLUTIONS
# ============================================

# 1. Round float to 2 decimal places
print("\n1. Round float to 2 decimal places")
num_float = float(input("Enter a float number: "))
print(f"Rounded: {round(num_float, 2)}")
print(f"Formatted: {num_float:.2f}")

# 2. Find largest and smallest of three numbers
print("\n2. Find largest and smallest of three numbers")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
print(f"Largest: {max(num1, num2, num3)}")
print(f"Smallest: {min(num1, num2, num3)}")

# 3. Kilometers to meters and centimeters
print("\n3. Kilometers to meters and centimeters")
km = float(input("Enter distance in kilometers: "))
print(f"Meters: {km * 1000}")
print(f"Centimeters: {km * 100000}")

# 4. Integer division and remainder
print("\n4. Integer division and remainder")
num_div1 = int(input("Enter first number: "))
num_div2 = int(input("Enter second number: "))
print(f"Integer division: {num_div1 // num_div2}")
print(f"Remainder: {num_div1 % num_div2}")

# 5. Celsius to Fahrenheit
print("\n5. Celsius to Fahrenheit")
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C = {fahrenheit}°F")

# 6. Get last digit of a number
print("\n6. Get last digit of a number")
num_last = int(input("Enter a number: "))
print(f"Last digit: {abs(num_last) % 10}")

# 7. Check if number is even
print("\n7. Check if number is even")
num_even = int(input("Enter a number: "))
print(f"Is even: {num_even % 2 == 0}")

# ============================================
# STRING SOLUTIONS
# ============================================

print("\n" + "=" * 50)
print("STRING SOLUTIONS")
print("=" * 50)

# 1. Calculate age from name and birth year
print("\n1. Calculate age from name and birth year")
name = input("Enter your name: ")
birth_year = int(input("Enter your birth year: "))
current_year = 2026
print(f"Hello {name}, you are {current_year - birth_year} years old.")

# 2. Extract car names from text
print("\n2. Extract car names from text")
txt = 'LMaasleitbtui'
print(f"Car names from '{txt}':")
print(f"  Slice 1: {txt[0:2]}")  # LM
print(f"  Slice 2: {txt[2:5]}")  # aas
print(f"  Slice 3: {txt[5:8]}")  # lei
print(f"  Slice 4: {txt[8:12]}") # tbtu

# 3. String operations
print("\n3. String operations")
text = input("Enter a string: ")
print(f"Length: {len(text)}")
print(f"Uppercase: {text.upper()}")
print(f"Lowercase: {text.lower()}")

# 4. Check palindrome
print("\n4. Check palindrome")
text_pal = input("Enter a string: ").lower()
cleaned = ''.join(char for char in text_pal if char.isalnum())
is_palindrome = cleaned == cleaned[::-1]
print(f"Is palindrome: {is_palindrome}")

# 5. Count vowels and consonants
print("\n5. Count vowels and consonants")
text_vowels = input("Enter a string: ").lower()
vowel_count = sum(1 for char in text_vowels if char in "aeiou" and char.isalpha())
consonant_count = sum(1 for char in text_vowels if char.isalpha() and char not in "aeiou")
print(f"Vowels: {vowel_count}")
print(f"Consonants: {consonant_count}")

# 6. Check if string contains another
print("\n6. Check if string contains another")
main_str = input("Enter the main string: ")
sub_str = input("Enter the substring: ")
print(f"Contains substring: {sub_str in main_str}")

# 7. Replace word in sentence
print("\n7. Replace word in sentence")
sentence = input("Enter a sentence: ")
word_to_replace = input("Enter word to replace: ")
replacement_word = input("Enter replacement word: ")
print(f"New sentence: {sentence.replace(word_to_replace, replacement_word)}")

# 8. First and last characters
print("\n8. First and last characters")
text_chars = input("Enter a string: ")
if text_chars:
    print(f"First character: {text_chars[0]}")
    print(f"Last character: {text_chars[-1]}")

# 9. Reverse a string
print("\n9. Reverse a string")
text_rev = input("Enter a string: ")
print(f"Reversed: {text_rev[::-1]}")

# 10. Count words in sentence
print("\n10. Count words in sentence")
sentence_words = input("Enter a sentence: ")
print(f"Word count: {len(sentence_words.split())}")

# 11. Check if string contains digits
print("\n11. Check if string contains digits")
text_digits = input("Enter a string: ")
print(f"Contains digits: {any(char.isdigit() for char in text_digits)}")

# 12. Join list of words
print("\n12. Join list of words")
words_input = input("Enter words separated by space: ").split()
separator = input("Enter separator (e.g., -, ,): ")
print(f"Joined: {separator.join(words_input)}")

# 13. Remove spaces from string
print("\n13. Remove spaces from string")
text_spaces = input("Enter a string: ")
print(f"Without spaces: {text_spaces.replace(' ', '')}")

# 14. Check if two strings are equal
print("\n14. Check if two strings are equal")
str_eq1 = input("Enter first string: ")
str_eq2 = input("Enter second string: ")
print(f"Strings are equal: {str_eq1 == str_eq2}")

# 15. Create acronym
print("\n15. Create acronym")
sentence_acronym = input("Enter a sentence: ")
acronym = ''.join(word[0].upper() for word in sentence_acronym.split() if word and word[0].isalpha())
print(f"Acronym: {acronym}")

# 16. Remove character from string
print("\n16. Remove character from string")
text_remove = input("Enter a string: ")
char_remove = input("Enter character to remove: ")
print(f"After removal: {text_remove.replace(char_remove, '')}")

# 17. Replace vowels with symbol
print("\n17. Replace vowels with symbol")
text_vowel_replace = input("Enter a string: ")
vowels_replace = "aeiouAEIOU"
for vowel in vowels_replace:
    text_vowel_replace = text_vowel_replace.replace(vowel, '*')
print(f"Modified: {text_vowel_replace}")

# 18. Check start and end words
print("\n18. Check start and end words")
text_check = input("Enter a string: ")
start_word = input("Enter word to check at start: ")
end_word = input("Enter word to check at end: ")
print(f"Starts with '{start_word}': {text_check.startswith(start_word)}")
print(f"Ends with '{end_word}': {text_check.endswith(end_word)}")

# ============================================
# BOOLEAN DATA TYPE SOLUTIONS
# ============================================

print("\n" + "=" * 50)
print("BOOLEAN DATA TYPE SOLUTIONS")
print("=" * 50)

# 1. Check username and password not empty
print("\n1. Check username and password not empty")
username = input("Enter username: ")
password = input("Enter password: ")
print(f"Credentials valid: {bool(username and password)}")

# 2. Check if two numbers are equal
print("\n2. Check if two numbers are equal")
num_bool1 = float(input("Enter first number: "))
num_bool2 = float(input("Enter second number: "))
print(f"Numbers are equal: {num_bool1 == num_bool2}")

# 3. Check if number is positive and even
print("\n3. Check if number is positive and even")
num_pos_even = int(input("Enter a number: "))
print(f"Is positive and even: {num_pos_even > 0 and num_pos_even % 2 == 0}")

# 4. Check if three numbers are all different
print("\n4. Check if three numbers are all different")
num_diff1 = float(input("Enter first number: "))
num_diff2 = float(input("Enter second number: "))
num_diff3 = float(input("Enter third number: "))
all_diff = (num_diff1 != num_diff2) and (num_diff1 != num_diff3) and (num_diff2 != num_diff3)
print(f"All numbers are different: {all_diff}")

# 5. Check if two strings have same length
print("\n5. Check if two strings have same length")
str_len1 = input("Enter first string: ")
str_len2 = input("Enter second string: ")
print(f"Strings have same length: {len(str_len1) == len(str_len2)}")

# 6. Check if divisible by both 3 and 5
print("\n6. Check if divisible by both 3 and 5")
num_divisible = int(input("Enter a number: "))
print(f"Divisible by 3 and 5: {num_divisible % 3 == 0 and num_divisible % 5 == 0}")

# 7. Check if sum of two numbers > 50
print("\n7. Check if sum of two numbers > 50")
num_sum1 = float(input("Enter first number: "))
num_sum2 = float(input("Enter second number: "))
print(f"Sum > 50: {(num_sum1 + num_sum2) > 50}")

# 8. Check if number is between 10 and 20 (inclusive)
print("\n8. Check if number is between 10 and 20 (inclusive)")
num_range = float(input("Enter a number: "))
print(f"Between 10 and 20 (inclusive): {10 <= num_range <= 20}")

print("\n" + "=" * 50)
print("ALL SOLUTIONS COMPLETED!")
print("=" * 50)