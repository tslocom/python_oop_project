#Part 1: Class defnition
class Student:
    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = grades

    def add_grade(self, grade):
        #  append new grade to list
        self.grades.append(grade)

    def average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        avg = self.average_grade()
        print("Average:", round(avg, 2)) #round to nearest .xx so the grade looks proper instead of .333333333

    def grades_tuple(self):
        return tuple(self.grades)

#Part 2 working with objects
print("Part 2")
s1 = Student("Alex Miller", "alex@email.com", [85, 90])
s2 = Student("Jamie Smith", "jsmith@univ.edu", [70, 75])
s3 = Student("Sam Reed", "s.reed@provider.com", [92, 88])

students = [s1, s2, s3]
for s in students:
    s.add_grade(88)
    s.add_grade(94)
    s.display_info()

#part 3 dictionary and set integration
print("Part 3")
student_dict = {s.email: s for s in students}

def get_student_by_email(email):
    return student_dict.get(email, "Student not found.")

print(f"Lookup result: {get_student_by_email('alex@email.com').name}")

all_grades = []
for s in students:
    all_grades.extend(s.grades)
unique_grades = set(all_grades)
print(f"Unique grades across everyone: {unique_grades}")

#part 4 tuple practice
print("Part 4")
example_student = s1
grades_as_tuple = example_student.grades_tuple()

try:
    grades_as_tuple[0] = 100
except TypeError as e:
    print(f"Caught expected error: {e}")
    print("Confirmed: You can't change a tuple after it's made.")

#part 5 list operations
print("Part 5")
for s in students:
    removed = s.grades.pop()
    print(f"Removed {removed} from {s.name}'s list.")
    
    print(f"{s.name}: First grade: {s.grades[0]}, Last grade: {s.grades[-1]}")
    print(f"Total grades remaining: {len(s.grades)}")