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