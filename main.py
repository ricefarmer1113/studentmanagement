import tkinter as tk
from tkinter import messagebox
from user_db import UserDataBase
from student import launch_student_management
from school import School
from school import Student
db=UserDataBase()
school_instance=School()
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Login System")
        self.geometry("800x800")
        self.resizable(False,False)
        self.container=tk.Frame(self)
        self.container.pack(fill="both",expand=True)
        self.frames={}
        self.logged_in_user=None
        self.logged_in_role=None
        for F in (SignInScreen,SignUpScreen,MainScreen,StudentViewScreen):
            frame=F(parent=self.container,controller=self)
            self.frames[F]=frame
            frame.place(relwidth=1,relheight=1)
        self.show_frame(SignInScreen)
    def show_frame(self,screen_class):
        frame=self.frames[screen_class]
        if screen_class==MainScreen:
            frame.update_username_display(self.logged_in_user,self.logged_in_role)
        elif screen_class==StudentViewScreen:
            frame.update_student_info(self.logged_in_user)
        frame.tkraise()
class SignInScreen(tk.Frame):
    def __init__(self,parent,controller):
        super().__init__(parent)
        self.controller=controller
        tk.Label(self,text="Sign In",font=("Arial",20)).pack(pady=10)
        tk.Label(self,text="Username").pack()
        self.user_name_entry=tk.Entry(self)
        self.user_name_entry.pack()
        tk.Label(self,text="Password").pack()
        self.password_entry=tk.Entry(self,show="*")
        self.password_entry.pack()
        tk.Button(self,text="Sign In",command=self.sign_in).pack(pady=20)
        tk.Button(self,text="Go to Sign Up",command=lambda:controller.show_frame(SignUpScreen)).pack()
    def sign_in(self):
        username=self.user_name_entry.get().lower()
        password=self.password_entry.get()
        if db.validate_users(username,password):
            role=db.get_user_role(username)
            self.controller.logged_in_user=username
            self.controller.logged_in_role=role
            messagebox.showinfo("Success","You've successfully signed in")
            if role=="teacher":
                self.controller.show_frame(MainScreen)
            else:
                self.controller.show_frame(StudentViewScreen)
        else:
            messagebox.showerror("Error","Your username or password is incorrect")
class SignUpScreen(tk.Frame):
    def __init__(self,parent,controller):
        super().__init__(parent)
        self.controller=controller
        tk.Label(self,text="Sign Up",font=("Arial",20)).pack(pady=10)
        tk.Label(self,text="Username").pack()
        self.user_name_entry=tk.Entry(self)
        self.user_name_entry.pack()
        tk.Label(self,text="Password").pack()
        self.password_entry=tk.Entry(self,show="*")
        self.password_entry.pack()
        tk.Label(self,text="Student ID").pack()
        self.student_id_entry=tk.Entry(self)
        self.student_id_entry.pack()
        tk.Label(self,text="Role").pack()
        self.role_var=tk.StringVar(value="student")
        tk.Radiobutton(self,text="Student",variable=self.role_var,value="student").pack()
        tk.Radiobutton(self,text="Teacher",variable=self.role_var,value="teacher").pack()
        tk.Button(self,text="Sign Up",command=self.sign_up).pack(pady=20)
        tk.Button(self,text="Go to Sign In",command=lambda:controller.show_frame(SignInScreen)).pack()
    def sign_up(self):
        username=self.user_name_entry.get()
        password=self.password_entry.get()
        student_id=self.student_id_entry.get()
        role=self.role_var.get()
        if db.user_exist(username):
            messagebox.showerror("Error","Username already exists")
        elif not username or not password or (role=="student" and not student_id):
            messagebox.showwarning("Warning","Please fill all required fields")
        elif role=="teacher" and student_id:
            messagebox.showerror("Error","Teachers should not have a student ID")
        else:
            db.add_user(username,password,student_id,role)
            if role=="student":
                new_student=Student(username,student_id,"N/A")
                school_instance.add_student(new_student)
            messagebox.showinfo("Success","Account created successfully")
            self.controller.logged_in_user=username
            self.controller.logged_in_role=role
            if role=="teacher":
                self.controller.show_frame(MainScreen)
            else:
                self.controller.show_frame(StudentViewScreen)
class MainScreen(tk.Frame):
    def __init__(self,parent,controller):
        super().__init__(parent)
        self.controller=controller
        self.userlabel=tk.Label(self,text="",font=("Arial",20))
        self.userlabel.pack(padx=10,pady=10)
        tk.Label(self,text="Welcome to main screen",font=("Arial",20)).pack(pady=10)
        self.open_btn=tk.Button(self,text="Open Student Management",command=self.open_management)
        self.open_btn.pack(pady=10)
        tk.Button(self,text="Log Out",command=self.logout).pack(pady=20)
    def update_username_display(self,username,role):
        self.userlabel.config(text=f"😁 {username}\nRole: {role}")
    def open_management(self):
        launch_student_management(school_instance)
    def logout(self):
        self.controller.logged_in_user=None
        self.controller.logged_in_role=None
        self.controller.show_frame(SignInScreen)
class StudentViewScreen(tk.Frame):
    def __init__(self,parent,controller):
        super().__init__(parent)
        self.controller=controller
        self.title_label=tk.Label(self,text="",font=("Arial",20))
        self.title_label.pack(pady=10)
        self.info_text=tk.Text(self,width=40,height=10,state="disabled")
        self.info_text.pack(pady=10)
        tk.Button(self,text="Log Out",command=self.logout).pack(pady=10)
    def update_student_info(self,username):
        student=school_instance.find_student_by_username(username)
        if student:
            self.title_label.config(text=f"Welcome, {student.name}!")
            self.info_text.config(state="normal")
            self.info_text.delete(1.0,tk.END)
            self.info_text.insert(tk.END,f"ID: {student.student_id}\n")
            self.info_text.insert(tk.END,f"Grade: {student.grade_level}\n")
            self.info_text.insert(tk.END,"Marks:\n")
            for subject,mark in student.marks.items():
                self.info_text.insert(tk.END,f"  {subject.capitalize()}: {mark}\n")
            self.info_text.config(state="disabled")
        else:
            self.title_label.config(text="Student not found")
            self.info_text.config(state="normal")
            self.info_text.delete(1.0,tk.END)
            self.info_text.insert(tk.END,"No data to display.")
            self.info_text.config(state="disabled")
    def logout(self):
        self.controller.logged_in_user=None
        self.controller.logged_in_role=None
        self
if __name__=="__main__":
    app=App()
    app.mainloop()
