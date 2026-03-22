import os
import string
from collections import Counter

# =========================
# 1. ZERO CHECK DECORATOR
# =========================

def check(func):
    def wrapper(a, b):
        if b == 0:
            return "Denominator can't be zero"
        return func(a, b)
    return wrapper

@check
def div(a, b):
    return a / b


# =========================
# 2. EMPLOYEE MANAGER
# =========================

EMP_FILE = "employees.txt"

def add_employee():
    emp_id = input("Employee ID: ")
    name = input("Name: ")
    position = input("Position: ")
    salary = input("Salary: ")

    with open(EMP_FILE, "a") as f:
        f.write(f"{emp_id},{name},{position},{salary}\n")

    print("Employee added.\n")


def view_employees():
    if not os.path.exists(EMP_FILE):
        print("No employee file found.\n")
        return

    with open(EMP_FILE, "r") as f:
        data = f.read()

    print("\nEmployee Records:")
    print(data if data else "No records.\n")


def search_employee():
    target = input("Enter Employee ID: ")

    found = False
    with open(EMP_FILE, "r") as f:
        for line in f:
            if line.startswith(target + ","):
                print("Found:", line)
                found = True

    if not found:
        print("Employee not found.\n")


def update_employee():
    target = input("Employee ID to update: ")
    updated = []

    with open(EMP_FILE, "r") as f:
        for line in f:
            parts = line.strip().split(",")
            if parts[0] == target:
                print("Enter new info:")
                parts[1] = input("New name: ")
                parts[2] = input("New position: ")
                parts[3] = input("New salary: ")
                line = ",".join(parts) + "\n"
            updated.append(line)

    with open(EMP_FILE, "w") as f:
        f.writelines(updated)

    print("Employee updated.\n")


def delete_employee():
    target = input("Employee ID to delete: ")
    kept = []

    with open(EMP_FILE, "r") as f:
        for line in f:
            if not line.startswith(target + ","):
                kept.append(line)

    with open(EMP_FILE, "w") as f:
        f.writelines(kept)

    print("Employee deleted (if existed).\n")


def employee_menu():
    while True:
        print("""
Employee Menu
1. Add
2. View
3. Search
4. Update
5. Delete
6. Back
""")

        choice = input("Choose: ")

        if choice == "1": add_employee()
        elif choice == "2": view_employees()
        elif choice == "3": search_employee()
        elif choice == "4": update_employee()
        elif choice == "5": delete_employee()
        elif choice == "6": break
        else: print("Invalid choice.\n")


# =========================
# 3. WORD FREQUENCY
# =========================

def word_counter():
    file_name = "sample.txt"

    if not os.path.exists(file_name):
        text = input("sample.txt not found. Type a paragraph:\n")
        with open(file_name, "w") as f:
            f.write(text)

    with open(file_name, "r") as f:
        text = f.read().lower()

    # remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()

    total = len(words)
    counter = Counter(words)

    top_n = input("How many top words? (default 5): ")
    top_n = int(top_n) if top_n.isdigit() else 5

    common = counter.most_common(top_n)

    print("\nTotal words:", total)
    print("Top words:")
    for w, c in common:
        print(f"{w} - {c}")

    with open("word_count_report.txt", "w") as f:
        f.write("Word Count Report\n")
        f.write(f"Total Words: {total}\n")
        f.write("Top Words:\n")
        for w, c in common:
            f.write(f"{w} - {c}\n")

    print("\nReport saved to word_count_report.txt\n")


# =========================
# MAIN MENU
# =========================

def main():
    while True:
        print("""
Main Menu
1. Test division decorator
2. Employee manager
3. Word counter
4. Exit
""")

        choice = input("Choose: ")

        if choice == "1":
            a = float(input("a: "))
            b = float(input("b: "))
            print("Result:", div(a, b), "\n")

        elif choice == "2":
            employee_menu()

        elif choice == "3":
            word_counter()

        elif choice == "4":
            break

        else:
            print("Invalid choice.\n")


main()