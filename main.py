class Student:
    def __init__(self, name, group, grades):
        self.name = name
        self.group = group
        self.grades = grades

    def average(self):
        if not self.grades:
            return 0
        return round(sum(self.grades) / len(self.grades), 1)

    def rating(self):
        if not self.grades:
            return "Баға жоқ"
        avg = self.average()
        if avg >= 90:
            return "Өте жақсы"
        elif avg >= 70:
            return "Жақсы"
        elif avg >= 50:
            return "Қанағаттанарлық"
        else:
            return "Қанағаттанарлықсыз"

students = [
    Student("Аружан", "П-24-64гб", [90, 85, 95]),
    Student("Дана", "П-24-64гб", [70, 75, 82]),
    Student("Мадина", "П-24-64гб", []),
]

for s in students:
    print("Студент:", s.name)
    print("Топ:", s.group)
    print("Бағалары:", s.grades)
    print("Орташа балл:", s.average())
    print("Үлгерім деңгейі:", s.rating())
    print()