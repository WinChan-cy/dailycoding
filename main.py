from models.student import Student
from manager.grade_manager import GradeManager
#test
s1=Student("Alice","S001")
s2=Student("Bob","S002")
s3=Student("Charlie","S003")
manager=GradeManager()
# 测试无学生情况 print(manager.get_top_student())
manager.add_student(s1)
manager.add_student(s2)
manager.add_student(s3)
s1.add_grade("Math",80)
s1.add_grade("English",90)
s2.add_grade("Math",85)
s3.add_grade("Math",90)
s3.add_grade("English",90)
print(manager.get_top_student())
#print(manager.find_student("S001"))