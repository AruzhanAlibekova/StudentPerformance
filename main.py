class Student:
    def __init__(self, name, group, grades):
        self.name = name
        self.group = group
        self.grades = grades

    def average(self):
        return sum(self.grades) / len(self.grades)

students = [Student("Аружан", "П-24-64гб", [90, 85, 95])]

for s in students:
    print("Студент:", s.name)
    print("Топ:", s.group)
    print("Бағалары:", s.grades)
    print("Орташа балл:", s.average())