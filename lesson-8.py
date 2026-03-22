
# =========================
# PART 1: MODEL A FARM
# =========================

class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")

    def info(self):
        print(f"Name: {self.name}, Age: {self.age}")


class Cow(Animal):
    def make_sound(self):
        print(f"{self.name} says: Moo!")

    def produce_milk(self):
        print(f"{self.name} produces milk.")


class Chicken(Animal):
    def make_sound(self):
        print(f"{self.name} says: Cluck!")

    def lay_egg(self):
        print(f"{self.name} laid an egg.")


class Horse(Animal):
    def make_sound(self):
        print(f"{self.name} says: Neigh!")

    def run(self):
        print(f"{self.name} is running fast.")


def demo_farm():
    print("\n--- FARM DEMO ---")
    cow = Cow("Bessie", 5)
    chicken = Chicken("Chicko", 2)
    horse = Horse("Thunder", 7)

    animals = [cow, chicken, horse]

    for animal in animals:
        animal.info()
        animal.eat()
        animal.sleep()
        animal.make_sound()
        print()


# =========================
# PART 2: BANK APPLICATION
# =========================

class Account:
    def __init__(self, account_number, name, balance):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def to_string(self):
        return f"{self.account_number},{self.name},{self.balance}"

    @staticmethod
    def from_string(data):
        acc_no, name, balance = data.split(",")
        return Account(acc_no, name, float(balance))


class Bank:
    def __init__(self):
        self.accounts = {}
        self.load_from_file()

    def generate_account_number(self):
        return str(len(self.accounts) + 1001)

    def create_account(self, name, initial_deposit):
        acc_no = self.generate_account_number()
        account = Account(acc_no, name, initial_deposit)
        self.accounts[acc_no] = account
        self.save_to_file()
        print(f"Account created successfully. Account Number: {acc_no}")

    def view_account(self, account_number):
        account = self.accounts.get(account_number)
        if account:
            print("Account Number:", account.account_number)
            print("Name:", account.name)
            print("Balance:", account.balance)
        else:
            print("Account not found.")

    def deposit(self, account_number, amount):
        account = self.accounts.get(account_number)
        if account and amount > 0:
            account.balance += amount
            self.save_to_file()
            print("Deposit successful.")
        else:
            print("Invalid account or amount.")

    def withdraw(self, account_number, amount):
        account = self.accounts.get(account_number)
        if not account:
            print("Account not found.")
        elif amount <= 0:
            print("Invalid amount.")
        elif amount > account.balance:
            print("Insufficient balance.")
        else:
            account.balance -= amount
            self.save_to_file()
            print("Withdrawal successful.")

    def save_to_file(self):
        with open("accounts.txt", "w") as file:
            for account in self.accounts.values():
                file.write(account.to_string() + "\n")

    def load_from_file(self):
        try:
            with open("accounts.txt", "r") as file:
                for line in file:
                    account = Account.from_string(line.strip())
                    self.accounts[account.account_number] = account
        except FileNotFoundError:
            pass


def bank_menu():
    bank = Bank()

    while True:
        print("\n--- BANK MENU ---")
        print("1. Create Account")
        print("2. View Account")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter name: ")
            deposit = float(input("Initial deposit: "))
            bank.create_account(name, deposit)

        elif choice == "2":
            acc_no = input("Enter account number: ")
            bank.view_account(acc_no)

        elif choice == "3":
            acc_no = input("Enter account number: ")
            amount = float(input("Enter amount: "))
            bank.deposit(acc_no, amount)

        elif choice == "4":
            acc_no = input("Enter account number: ")
            amount = float(input("Enter amount: "))
            bank.withdraw(acc_no, amount)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    demo_farm()
    bank_menu()
