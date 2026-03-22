import random
import re

# ============================================
# THEORY QUESTIONS
# ============================================

def theory_questions():
    print("=" * 60)
    print("THEORY QUESTIONS")
    print("=" * 60)
    
    print("\n1. Difference between continue and break statements:")
    print("""
    - break: Completely terminates the loop and exits it immediately
    - continue: Skips the current iteration and moves to the next iteration
    """)
    
    print("\n2. Difference between for loop and while loop:")
    print("""
    for loop:
    - Used when number of iterations is known beforehand
    - Iterates over a sequence (list, tuple, string, range, etc.)
    - Syntax: for item in sequence:
    
    while loop:
    - Used when number of iterations is not known
    - Continues while a condition is True
    - Syntax: while condition:
    - Risk of infinite loop if condition never becomes False
    """)
    
    print("\n3. Nested for loop example:")
    print("Nested loops are loops inside loops:")
    print("""
    Example - Multiplication table:
    for i in range(1, 4):
        for j in range(1, 4):
            print(f"{i} × {j} = {i*j}")
        print()  # Empty line after each row
    """)
    
    # Demonstrate nested loop
    print("Demonstration:")
    for i in range(1, 4):
        for j in range(1, 4):
            print(f"  {i} × {j} = {i*j}")
        print()

# ============================================
# HOMEWORK SOLUTIONS
# ============================================

# Homework 1: Return uncommon elements of lists
def uncommon_elements(list1, list2):
    """
    Return uncommon elements of two lists.
    Elements that appear in one list but not the other.
    """
    result = []
    
    # Check elements in list1 that are not in list2 (considering counts)
    temp_list2 = list2.copy()
    for item in list1:
        if item in temp_list2:
            temp_list2.remove(item)  # Remove one occurrence
        else:
            result.append(item)  # Item is uncommon
    
    # Check elements in list2 that are not in list1 (considering counts)
    temp_list1 = list1.copy()
    for item in list2:
        if item in temp_list1:
            temp_list1.remove(item)  # Remove one occurrence
        else:
            result.append(item)  # Item is uncommon
    
    return result

# Homework 2: Print squares less than n
def print_squares(n):
    """Print square of each number less than n."""
    print(f"\nSquares less than {n}:")
    i = 1
    while i**2 < n:
        print(f"  {i**2}")
        i += 1

# Homework 3: Insert underscore after every third character with special rules
def insert_underscores(txt):
    """Insert underscore after every third character with special rules."""
    result = ""
    counter = 0
    vowels = "aeiouAEIOU"
    
    i = 0
    while i < len(txt):
        result += txt[i]
        counter += 1
        
        # Check if we should insert underscore
        if counter == 3 and i != len(txt) - 1:
            # Check next character
            if i + 1 < len(txt):
                next_char = txt[i + 1]
                # Check current or next character conditions
                current_char = txt[i]
                if (current_char in vowels or 
                    current_char == '_' or
                    next_char in vowels or 
                    next_char == '_'):
                    # Skip underscore for this position
                    counter = 3  # Keep counter at 3 to check next iteration
                else:
                    result += "_"
                    counter = 0
        elif counter == 4 and i != len(txt) - 1:
            # Force insert underscore if we skipped last time
            result += "_"
            counter = 1
        
        i += 1
    
    return result

# Homework 4: Number Guessing Game
def number_guessing_game():
    """Number guessing game with 10 attempts."""
    print("\n" + "=" * 60)
    print("NUMBER GUESSING GAME")
    print("=" * 60)
    
    play_again = True
    
    while play_again:
        # Generate random number
        secret_number = random.randint(1, 100)
        attempts = 10
        
        print(f"\nI'm thinking of a number between 1 and 100.")
        print(f"You have {attempts} attempts to guess it!")
        
        for attempt in range(1, attempts + 1):
            # Get user guess
            try:
                guess = int(input(f"\nAttempt {attempt}/{attempts}. Enter your guess: "))
            except ValueError:
                print("Please enter a valid number!")
                continue
            
            # Check guess
            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print(f"🎉 Congratulations! You guessed it right! The number was {secret_number}.")
                break
            
            # Check if last attempt
            if attempt == attempts:
                print(f"\n💀 You lost! The number was {secret_number}.")
        
        # Ask to play again
        play_again_input = input("\nWant to play again? (yes/no): ").strip().lower()
        play_again = play_again_input in ['y', 'yes', 'ok', 'yeah', 'yep']
        
        if not play_again:
            print("Thanks for playing! Goodbye!")
            break

# Homework 5: Password Checker
def password_checker():
    """Check if password meets criteria."""
    print("\n" + "=" * 60)
    print("PASSWORD CHECKER")
    print("=" * 60)
    
    password = input("Enter a password: ").strip()
    
    # Check length
    if len(password) < 8:
        print("❌ Parolingiz juda ham qisqa (kamida 8ta belgidan iborat bo'lishi shart).")
        return
    
    # Check for uppercase letter
    has_upper = any(char.isupper() for char in password)
    if not has_upper:
        print("❌ Password must contain at least one uppercase letter.")
        return
    
    # Check for lowercase letter
    has_lower = any(char.islower() for char in password)
    if not has_lower:
        print("❌ Password must contain at least one lowercase letter.")
        return
    
    # Check for digit
    has_digit = any(char.isdigit() for char in password)
    if not has_digit:
        print("❌ Password must contain at least one digit.")
        return
    
    # Check for special character
    has_special = any(not char.isalnum() for char in password)
    if not has_special:
        print("❌ Password must contain at least one special character.")
        return
    
    print("✅ Kuchli parol!")

# Homework 6: Prime Numbers
def print_primes():
    """Print all prime numbers between 1 and 100."""
    print("\n" + "=" * 60)
    print("PRIME NUMBERS (1-100)")
    print("=" * 60)
    
    primes = []
    
    for num in range(2, 101):  # 1 is not prime
        is_prime = True
        
        # Check divisibility
        for divisor in range(2, int(num**0.5) + 1):
            if num % divisor == 0:
                is_prime = False
                break
        
        if is_prime:
            primes.append(num)
    
    # Print in a nice format
    print("Prime numbers between 1 and 100:")
    for i in range(0, len(primes), 10):
        row = primes[i:i+10]
        print("  " + " ".join(f"{num:3}" for num in row))
    
    print(f"\nTotal: {len(primes)} prime numbers found.")

# ============================================
# BONUS CHALLENGE: Rock Paper Scissors
# ============================================

def rock_paper_scissors():
    """Rock, Paper, Scissors game."""
    print("\n" + "=" * 60)
    print("ROCK, PAPER, SCISSORS GAME")
    print("=" * 60)
    print("First to 5 points wins the match!")
    
    choices = ['rock', 'paper', 'scissors']
    player_score = 0
    computer_score = 0
    
    while player_score < 5 and computer_score < 5:
        print(f"\nScore: You {player_score} - {computer_score} Computer")
        
        # Get player choice
        player_choice = input("Enter your choice (rock/paper/scissors): ").strip().lower()
        
        if player_choice not in choices:
            print("Invalid choice! Please enter rock, paper, or scissors.")
            continue
        
        # Get computer choice
        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")
        
        # Determine winner
        if player_choice == computer_choice:
            print("It's a tie!")
        elif (player_choice == 'rock' and computer_choice == 'scissors') or \
             (player_choice == 'paper' and computer_choice == 'rock') or \
             (player_choice == 'scissors' and computer_choice == 'paper'):
            print("🎉 BU BOSQICHDA SIZ G'ALABA QOZONDINGIZ")
            player_score += 1
        else:
            print("💻 BU BOSQICHDA KOMPYUTER YUTDI")
            computer_score += 1
    
    # Game over
    print("\n" + "=" * 40)
    print("GAME OVER!")
    print(f"Final Score: You {player_score} - {computer_score} Computer")
    
    if player_score > computer_score:
        print("🎊 TABRIKLAYMIZ! SIZ G'ALABA QOZONDINGIZ! 🎊")
    else:
        print("💻 KOMPYUTER YUTDI!")
    print("=" * 40)

# ============================================
# MAIN FUNCTION TO RUN ALL SOLUTIONS
# ============================================

def main():
    print("COMPREHENSIVE LOOP & GAME SOLUTIONS")
    print("=" * 60)
    
    # Run theory questions
    theory_questions()
    
    # Homework 1: Uncommon elements
    print("\n" + "=" * 60)
    print("HOMEWORK 1: Uncommon Elements")
    print("=" * 60)
    
    test_cases = [
        ([1, 1, 2], [2, 3, 4]),
        ([1, 2, 3], [4, 5, 6]),
        ([1, 1, 2, 3, 4, 2], [1, 3, 4, 5])
    ]
    
    for i, (list1, list2) in enumerate(test_cases, 1):
        result = uncommon_elements(list1, list2)
        print(f"\nTest Case {i}:")
        print(f"  list1: {list1}")
        print(f"  list2: {list2}")
        print(f"  Result: {result}")
    
    # Homework 2: Print squares
    print("\n" + "=" * 60)
    print("HOMEWORK 2: Print Squares Less Than n")
    print("=" * 60)
    print_squares(5)
    
    # Homework 3: Insert underscores
    print("\n" + "=" * 60)
    print("HOMEWORK 3: Insert Underscores")
    print("=" * 60)
    
    test_strings = ["hello", "assalom", "abcabcdabcdeabcdefabcdefg"]
    for test_str in test_strings:
        result = insert_underscores(test_str)
        print(f"\nInput:  {test_str}")
        print(f"Output: {result}")
    
    # Homework 4: Number Guessing Game (commented to avoid interrupting flow)
    # Uncomment to play
    # number_guessing_game()
    
    # Homework 5: Password Checker
    print("\n" + "=" * 60)
    print("HOMEWORK 5: Password Checker")
    print("=" * 60)
    
    # Test with example passwords
    test_passwords = ["weak", "weakpass", "Strong1!", "StrongPassword123!", "NoSpecial1"]
    
    for pwd in test_passwords:
        print(f"\nTesting password: '{pwd}'")
        # Simulate the check
        if len(pwd) < 8:
            print("  ❌ Juda Qisqa")
        elif not any(c.isupper() for c in pwd):
            print("  ❌ No uppercase")
        elif not any(c.islower() for c in pwd):
            print("  ❌ No lowercase")
        elif not any(c.isdigit() for c in pwd):
            print("  ❌ No digit")
        elif all(c.isalnum() for c in pwd):
            print("  ❌ No special character")
        else:
            print("  ✅ Kuchli parol!")
    
    # Homework 6: Prime Numbers
    print_primes()
    
    # Bonus Challenge: Rock Paper Scissors (commented to avoid interrupting flow)
    # Uncomment to play
    # rock_paper_scissors()
    
    # Interactive menu
    print("\n" + "=" * 60)
    print("INTERACTIVE MENU")
    print("=" * 60)
    
    while True:
        print("\nChoose an option:")
        print("1. Play Number Guessing Game")
        print("2. Check Password Strength")
        print("3. Play Rock Paper Scissors")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            number_guessing_game()
        elif choice == '2':
            password_checker()
        elif choice == '3':
            rock_paper_scissors()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1-4.")

if __name__ == "__main__":
    main()