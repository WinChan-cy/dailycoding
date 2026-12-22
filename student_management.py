#!/usr/bin/env python
# coding: utf-8

# In[ ]:


#course
class Course:
    def __init__(self,name,number,credits):
        self.name=name
        self.number=number
        self.credits=credits
    def introduce(self):
        print(f"Course:{self.name}\nCourse ID:{self.number}\nCredits:{self.credits}")


#student
class Student:
    def __init__(self,name,student_id):
        self.__grades={}
        self.name=name
        self.student_id=student_id
    @property
    def grades(self):
        return self.__grades.copy()
        
    def __len__(self):
        return len(self.grades)

    def __str__(self):
        return f"姓名{self.name},学号：{self.student_id}"

    def __repr__(self):
        return f"Student(name='{self.name}',student_id='{self.student_id}')"
        
    def add_grade(self,grade_name,score):
        if 0<= score<=100:
            self.__grades[grade_name]=score
        else:
            raise ValueError("成绩不符合规则")
    def get_average(self):
        if len(self.grades)>0:
            average=sum(self.grades.values())/len(self.grades)
        else:
            return 0
        return average


#management
class GradeManager:
    def __init__(self):
        self.students={}
    def add_student(self,student):
        if student.student_id in self.students:
            print("该学号已经存在")
        else:
            self.students[student.student_id]=student
    def find_student(self,student_id):
        if student_id in self.students:
           return self.students[student_id]
        else:
            return None
    def remove_student(self,student_id):
        if student_id in self.students:
            del self.students[student_id]
        else:
            print("学号不存在")
    def add_grade(self,student_id,grade_name,score):
        student=self.find_student(student_id)
        try:
            if student:
                student.add_grade(grade_name,score)
            else:
                print("学号不存在")
        except (ValueError,TypeError) as e:
            print("成绩不符合规则，请重新输入",e)

    def show_all_students(self):
        for student_id,student in self.students.items():
            average=student.get_average()
            print(student.name,student.student_id,average)
    def get_top_student(self):
        if len(self.students)==0:
            return None
            
        top_student=None
        top_average=-1
        for student_id,student in self.students.items():
            average=student.get_average()
            if average>top_average:
                top_average=average
                top_student=student
        return top_student

#test
if __name__ == "__main__":
    s1=Student("Alice","S001")
    s2=Student("Bob","S002")
    c1=Course("Python","C001",3)
    s1.add_grade("Math",90)
    s1.add_grade("Python",80)
    s2.add_grade("Math",70)
    print(s1.grades)
    print(s2.grades)
    c1.introduce()
    m1=GradeManager()
    m1.add_student(s1)
    m1.add_student(s2)
    m1.add_grade("S001","English",95)
    m1.add_grade("S001","Python",85)
    print("\n--- All Students ---")
    m1.show_all_students()
    print("\n--- Find Student ---")
    student=m1.find_student("S001")
    print(student.name)
    print("\n--- Top Student ---")
    top=m1.get_top_student()
    print(top.name,top.get_average())
    print("\n--- Remove Student ---")
    m1.remove_student("S002")
    print(m1.find_student("S002"))

