import os
path=r"userdb.xlsx"
from openpyxl import Workbook,load_workbook
class UserDataBase:
    def __init__(self,file_path=path):
        self.file_path=file_path
        self.sheetname="Users"
        self.initialize_excel()
    def initialize_excel(self):
        if not os.path.exists(self.file_path):
            wb=Workbook()
            ws=wb.active
            ws.title=self.sheetname
            ws.append(["username","password","studentid","role"])
            wb.save(self.file_path)
    def loading_excel(self):
        return load_workbook(self.file_path)
    def add_user(self,name,password,studentid,role):
        if self.user_exist(name.lower()):
            print("Username already exists.")
            return
        wb=self.loading_excel()
        ws=wb[self.sheetname]
        ws.append([name,password,studentid,role])
        wb.save(self.file_path)
        print("Success")
    def user_exist(self,name):
        wb=self.loading_excel()
        ws=wb[self.sheetname]
        for row in ws.iter_rows(min_row=2,values_only=True):
            if row[0] and row[0].lower()==name.lower():
                return True
        return False
    def validate_users(self,name,password):
        wb=self.loading_excel()
        ws=wb[self.sheetname]
        for row in ws.iter_rows(min_row=2,values_only=True):
            if row[0].lower()==name.lower() and row[1]==password:
                return row[3]
        return None
    def get_user_role(self,name):
        wb=self.loading_excel()
        ws=wb[self.sheetname]
        for row in ws.iter_rows(min_row=2,values_only=True):
            if row[0].lower()==name.lower():
                return row[3]
        return None
