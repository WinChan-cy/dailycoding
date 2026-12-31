from models.student import Student


class GradeManager:
    def __init__(self):
        self.students = {}

    def add_student(self, student):
        if student.student_id in self.students:
            print("该学号已经存在")
        else:
            self.students[student.student_id] = student

    def find_student(self, student_id):
        if student_id in self.students:
            return self.students[student_id]
        else:
            return None

    def remove_student(self, student_id):
        if student_id in self.students:
            del self.students[student_id]
        else:
            print("学号不存在")

    def add_grade(self, student_id, grade_name, score):
        student = self.find_student(student_id)
        try:
            if student:
                student.add_grade(grade_name, score)
            else:
                print("学号不存在")
        except (ValueError, TypeError) as e:
            print("成绩不符合规则，请重新输入", e)

    def show_all_students(self):
        for student_id, student in self.students.items():
                average = student.get_average()
                if average is None:
                    print(student.name,"暂无成绩")
                else:
                    print(student.name, student.student_id, average)
            

    def get_top_student(self):
        if len(self.students) == 0:
            return None

        top_student = None
        top_average = -1

        for student_id, student in self.students.items():
            average = student.get_average()
            if average is None:
                continue
            elif average >= top_average:
                top_average = average
                top_student = student

        return top_student