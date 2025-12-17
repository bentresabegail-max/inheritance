# ===============================
# 1. Single Inheritance
# ===============================

class Person:
    def introduce(self):
        return "I am a person."

class Student(Person):
    def study(self):
        return "I am studying."

# ===============================
# 2. Multiple Inheritance
# ===============================

class Academic:
    def __init__(self, subject):
        self.subject = subject

class Athlete:
    def __init__(self, sport):
        self.sport = sport

class ScholarAthlete(Academic, Athlete):
    def __init__(self, subject, sport):
        Academic.__init__(self, subject)
        Athlete.__init__(self, sport)

    def info(self):
        return f"Studies {self.subject} and plays {self.sport}."

# ===============================
# 3. Multilevel Inheritance
# ===============================

class Employee:
    def work(self):
        return "Employee is working."

class Manager(Employee):
    def manage(self):
        return "Manager is managing."

class Director(Manager):
    def lead(self):
        return "Director is leading the company."

# ===============================
# 4. Hierarchical Inheritance
# ===============================

class Vehicle:
    def start(self):
        return "Vehicle started."

class Car(Vehicle):
    def drive(self):
        return "Car is driving."

class Motorcycle(Vehicle):
    def ride(self):
        return "Motorcycle is riding."

# ===============================
# 5. Hybrid Inheritance
# ===============================

class Human:
    def speak(self):
        return "Human can speak."

class Worker(Human):
    def work(self):
        return "Worker is working."

class Learner(Human):
    def learn(self):
        return "Learner is learning."

class Intern(Worker, Learner):
    def experience(self):
        return "Intern is gaining experience."

# ===============================
# Program Execution
# ===============================

print("=== Single Inheritance ===")
student = Student()
print(student.introduce())
print(student.study())

print("\n=== Multiple Inheritance ===")
scholar_athlete = ScholarAthlete("Computer Science", "Basketball")
print(scholar_athlete.info())

print("\n=== Multilevel Inheritance ===")
director = Director()
print(director.work())
print(director.manage())
print(director.lead())

print("\n=== Hierarchical Inheritance ===")
car = Car()
motorcycle = Motorcycle()
print(car.start())
print(car.drive())
print(motorcycle.start())
print(motorcycle.ride())

print("\n=== Hybrid Inheritance ===")
intern = Intern()
print(intern.speak())
print(intern.work())
print(intern.learn())
print(intern.experience())
