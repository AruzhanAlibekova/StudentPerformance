class Student:
    def __init__(self, name, group, grades):
        self.name = name
        self.group = group
        self.grades = grades

        def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def rating(self):
        if not self.grades:
            return "Баға жоқ"
        avg = self.average()

students = [Student("Аружан", "П-24-64гб", [90, 85, 95])]

for s in students:
    print("Студент:", s.name)
    print("Топ:", s.group)
    print("Бағалары:", s.grades)
    print("Орташа балл:", s.average())
    print("Үлгерім деңгейі:", s.rating())