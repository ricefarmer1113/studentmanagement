import openpyxl
from openpyxl import Workbook
class Student:
    def __init__(self,name,student_id,grade_level,marks=None):
        self.name=name
        self.student_id=student_id
        self.grade_level=grade_level
        self.marks=marks if marks else {"english":0,"math":0,"science":0}
    def status(self):
        avg=sum(self.marks.values())/len(self.marks)
        return "Pass" if avg>=40 else "Fail"
class School:
    def __init__(self):
        self.studentData=[]
    def add_student(self,student):
        self.studentData.append(student)
        print(f"{student.name} with ID {student.student_id} added to grade {student.grade_level}")
    def get_all_students(self):
        return self.studentData
    def save_data(self):
        wb=Workbook()
        ws=wb.active
        ws.title="School Management"
        ws.append(["Name","Student ID","Grade Level","English","Math","Science","Status"])
        for s in self.studentData:
            ws.append([s.name,s.student_id,s.grade_level,s.marks.get("english",0),s.marks.get("math",0),s.marks.get("science",0),s.status()])
        wb.save("schooldata.xlsx")
        print("Data saved")
    def find_student(self,name):
        return [s for s in self.studentData if s.name.lower()==name.lower()]
    def find_student_by_username(self,username):
        for s in self.studentData:
            if s.name.lower()==username.lower():
                return s
        return None
