from models.student import Student
from manager.grade_manager import GradeManager
s1=Student("Alice","S001")
manager=GradeManager()
manager.add_student(s1)
print(manager.find_student("S001"))