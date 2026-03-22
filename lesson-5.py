# lesson-5.py
# =========================
# Task 1: Temperature Converter
# =========================

def convert_cel_to_far(c):
    return c * 9 / 5 + 32


def convert_far_to_cel(f):
    return (f - 32) * 5 / 9


# =========================
# Task 2: Investment Growth
# =========================

def invest(amount, rate, years):
    for year in range(1, years + 1):
        amount += amount * rate
        print(f"year {year}: ${amount:.2f}")


# =========================
# Task 3: Factors of a Number
# =========================

def print_factors(n):
    for i in range(1, n + 1):
        if n % i == 0:
            print(f"{i} is a factor of {n}")


# =========================
# Task 4: University Statistics
# =========================

universities = [
    ['California Institute of Technology', 2175, 37704],
    ['Harvard', 19627, 39849],
    ['Massachusetts Institute of Technology', 10566, 40732],
    ['Princeton', 7802, 37000],
    ['Rice', 5879, 35551],
    ['Stanford', 19535, 40569],
    ['Yale', 11701, 40500]
]


def enrollment_stats(data):
    students = []
    tuition = []
    for uni in data:
        students.append(uni[1])
        tuition.append(uni[2])
    return students, tuition


def mean(lst):
    return sum(lst) / len(lst)


def median(lst):
    lst = sorted(lst)
    n = len(lst)
    mid = n // 2
    if n % 2 == 0:
        return (lst[mid - 1] + lst[mid]) / 2
    else:
        return lst[mid]


# =========================
# Task 5: Prime Number Check
# =========================

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# =========================
# MAIN PROGRAM
# =========================

if __name__ == "__main__":

    # Task 1
    f = float(input("Enter a temperature in degrees F: "))
    c = convert_far_to_cel(f)
    print(f"{f} degrees F = {c:.2f} degrees C\n")

    c = float(input("Enter a temperature in degrees C: "))
    f = convert_cel_to_far(c)
    print(f"{c} degrees C = {f:.2f} degrees F\n")

    # Task 2
    amount = float(input("Enter initial investment amount: "))
    rate = float(input("Enter annual rate (example 0.05): "))
    years = int(input("Enter number of years: "))
    invest(amount, rate, years)
    print()

    # Task 3
    n = int(input("Enter a positive integer: "))
    print_factors(n)
    print()

    # Task 4
    students, tuition = enrollment_stats(universities)

    print("*" * 30)
    print(f"Total students: {sum(students):,}")
    print(f"Total tuition: $ {sum(tuition):,}\n")

    print(f"Student mean: {mean(students):,.2f}")
    print(f"Student median: {median(students):,}\n")

    print(f"Tuition mean: $ {mean(tuition):,.2f}")
    print(f"Tuition median: $ {median(tuition):,}")
    print("*" * 30)

    # Task 5
    num = int(input("\nEnter a number to check prime: "))
    print(is_prime(num))
