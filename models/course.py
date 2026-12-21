#course
class Course:
    def __init__(self,name,number,credits):
        self.name=name
        self.number=number
        self.credits=credits
    def introduce(self):
        print(f"Course:{self.name}\nCourse ID:{self.number}\nCredits:{self.credits}")