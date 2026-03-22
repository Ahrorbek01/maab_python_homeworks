import math
import json
import csv
import os
from abc import ABC, abstractmethod

# ==================================================
# 1. VECTOR CLASS
# ==================================================

class Vector:
    def __init__(self, *components):
        if len(components) == 0:
            raise ValueError("Vector must have at least one dimension")
        self.components = tuple(components)

    def _check_dim(self, other):
        if len(self.components) != len(other.components):
            raise ValueError("Vectors must have same dimension")

    def __add__(self, other):
        self._check_dim(other)
        return Vector(*[a + b for a, b in zip(self.components, other.components)])

    def __sub__(self, other):
        self._check_dim(other)
        return Vector(*[a - b for a, b in zip(self.components, other.components)])

    def __mul__(self, other):
        # dot product
        if isinstance(other, Vector):
            self._check_dim(other)
            return sum(a * b for a, b in zip(self.components, other.components))
        # scalar multiply
        return Vector(*[a * other for a in self.components])

    def __rmul__(self, scalar):
        return self.__mul__(scalar)

    def magnitude(self):
        return math.sqrt(sum(a*a for a in self.components))

    def normalize(self):
        mag = self.magnitude()
        if mag == 0:
            raise ValueError("Cannot normalize zero vector")
        return Vector(*[a/mag for a in self.components])

    def __str__(self):
        return f"Vector{self.components}"


# ==================================================
# 2. EMPLOYEE MANAGER (OOP)
# ==================================================

class Employee:
    def __init__(self, emp_id, name, position, salary):
        self.emp_id = emp_id
        self.name = name
        self.position = position
        self.salary = salary

    def __str__(self):
        return f"{self.emp_id}, {self.name}, {self.position}, {self.salary}"

    @staticmethod
    def from_line(line):
        parts = line.strip().split(",")
        return Employee(parts[0], parts[1], parts[2], parts[3])


class EmployeeManager:
    FILE = "employees.txt"

    def load(self):
        employees = []
        if not os.path.exists(self.FILE):
            return employees
        with open(self.FILE, "r") as f:
            for line in f:
                employees.append(Employee.from_line(line))
        return employees

    def save(self, employees):
        with open(self.FILE, "w") as f:
            for emp in employees:
                f.write(str(emp) + "\n")

    def add_employee(self):
        employees = self.load()

        emp_id = input("Employee ID: ")
        if any(e.emp_id == emp_id for e in employees):
            print("ID must be unique!")
            return

        name = input("Name: ")
        position = input("Position: ")
        salary = input("Salary: ")

        employees.append(Employee(emp_id, name, position, salary))
        self.save(employees)
        print("Employee added!")

    def view_all(self):
        employees = self.load()
        if not employees:
            print("No records.")
            return
        for e in employees:
            print(e)

    def search(self):
        emp_id = input("Search ID: ")
        for e in self.load():
            if e.emp_id == emp_id:
                print("Found:", e)
                return
        print("Not found.")

    def update(self):
        emp_id = input("Update ID: ")
        employees = self.load()

        for e in employees:
            if e.emp_id == emp_id:
                e.name = input("New name: ")
                e.position = input("New position: ")
                e.salary = input("New salary: ")
                self.save(employees)
                print("Updated!")
                return
        print("Not found.")

    def delete(self):
        emp_id = input("Delete ID: ")
        employees = self.load()
        employees = [e for e in employees if e.emp_id != emp_id]
        self.save(employees)
        print("Deleted (if existed).")

    def menu(self):
        while True:
            print("""
Employee Manager
1 Add
2 View
3 Search
4 Update
5 Delete
6 Exit
""")
            c = input("Choice: ")
            if c == "1": self.add_employee()
            elif c == "2": self.view_all()
            elif c == "3": self.search()
            elif c == "4": self.update()
            elif c == "5": self.delete()
            elif c == "6": break


# ==================================================
# 3. TODO APP (FORMAT-AGNOSTIC DESIGN)
# ==================================================

class Storage(ABC):
    @abstractmethod
    def save(self, tasks): pass

    @abstractmethod
    def load(self): pass


class JSONStorage(Storage):
    FILE = "tasks.json"

    def save(self, tasks):
        with open(self.FILE, "w") as f:
            json.dump(tasks, f, indent=2)

    def load(self):
        if not os.path.exists(self.FILE):
            return []
        with open(self.FILE) as f:
            return json.load(f)


class CSVStorage(Storage):
    FILE = "tasks.csv"

    def save(self, tasks):
        with open(self.FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=tasks[0].keys() if tasks else [])
            if tasks:
                writer.writeheader()
                writer.writerows(tasks)

    def load(self):
        if not os.path.exists(self.FILE):
            return []
        with open(self.FILE) as f:
            reader = csv.DictReader(f)
            return list(reader)


class TodoApp:
    def __init__(self, storage):
        self.storage = storage
        self.tasks = self.storage.load()

    def add(self):
        task = {
            "id": input("Task ID: "),
            "title": input("Title: "),
            "desc": input("Description: "),
            "date": input("Due date: "),
            "status": input("Status: ")
        }
        self.tasks.append(task)
        print("Task added.")

    def view(self):
        for t in self.tasks:
            print(t)

    def update(self):
        tid = input("Update ID: ")
        for t in self.tasks:
            if t["id"] == tid:
                t["title"] = input("New title: ")
                t["desc"] = input("New desc: ")
                t["date"] = input("New date: ")
                t["status"] = input("New status: ")
                print("Updated.")
                return
        print("Not found.")

    def delete(self):
        tid = input("Delete ID: ")
        self.tasks = [t for t in self.tasks if t["id"] != tid]

    def filter(self):
        s = input("Status: ")
        for t in self.tasks:
            if t["status"] == s:
                print(t)

    def save(self):
        self.storage.save(self.tasks)
        print("Saved.")

    def menu(self):
        while True:
            print("""
Todo App
1 Add
2 View
3 Update
4 Delete
5 Filter
6 Save
7 Exit
""")
            c = input("Choice: ")
            if c == "1": self.add()
            elif c == "2": self.view()
            elif c == "3": self.update()
            elif c == "4": self.delete()
            elif c == "5": self.filter()
            elif c == "6": self.save()
            elif c == "7": break


# ==================================================
# MAIN MENU
# ==================================================

def main():
    while True:
        print("""
Main Menu
1 Vector demo
2 Employee manager
3 Todo app (JSON)
4 Todo app (CSV)
5 Exit
""")
        c = input("Choice: ")

        if c == "1":
            v1 = Vector(1,2,3)
            v2 = Vector(4,5,6)
            print("v1+v2 =", v1+v2)
            print("dot =", v1*v2)
            print("unit =", v1.normalize())

        elif c == "2":
            EmployeeManager().menu()

        elif c == "3":
            TodoApp(JSONStorage()).menu()

        elif c == "4":
            TodoApp(CSVStorage()).menu()

        elif c == "5":
            break


main()
