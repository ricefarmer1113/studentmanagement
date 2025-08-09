# student.py
import tkinter as tk
from tkinter import messagebox
from school import Student
def launch_student_management(school_instance):
    window=tk.Tk()
    window.title("Student Management")
    window.geometry("500x550")
    tk.Label(window,text="Search Student Name:").grid(row=0,column=0,padx=5,pady=5)
    search_entry=tk.Entry(window);search_entry.grid(row=0,column=1,padx=5,pady=5)
    search_results_label=tk.Label(window,text="",fg="red");search_results_label.grid(row=1,column=0,columnspan=2)
    tk.Label(window,text="Name:").grid(row=2,column=0,padx=5,pady=5)
    new_name_entry=tk.Entry(window);new_name_entry.grid(row=2,column=1,padx=5,pady=5)
    tk.Label(window,text="Student ID:").grid(row=3,column=0,padx=5,pady=5)
    new_id_entry=tk.Entry(window);new_id_entry.grid(row=3,column=1,padx=5,pady=5)
    tk.Label(window,text="Grade:").grid(row=4,column=0,padx=5,pady=5)
    new_grade_entry=tk.Entry(window);new_grade_entry.grid(row=4,column=1,padx=5,pady=5)
    tk.Label(window,text="English:").grid(row=5,column=0,padx=5,pady=5)
    english_entry=tk.Entry(window);english_entry.grid(row=5,column=1,padx=5,pady=5)
    tk.Label(window,text="Math:").grid(row=6,column=0,padx=5,pady=5)
    math_entry=tk.Entry(window);math_entry.grid(row=6,column=1,padx=5,pady=5)
    tk.Label(window,text="Science:").grid(row=7,column=0,padx=5,pady=5)
    science_entry=tk.Entry(window);science_entry.grid(row=7,column=1,padx=5,pady=5)
    current_student={"obj":None}
    def search_student():
        name=search_entry.get().strip()
        if not name:messagebox.showerror("Error","Enter a student name");return
        result=school_instance.find_student(name)
        if result:
            student=result[0];current_student["obj"]=student
            search_results_label.config(text=f"Found: {student.name}")
            english_entry.delete(0,tk.END);english_entry.insert(0,str(student.marks.get("english",0)))
            math_entry.delete(0,tk.END);math_entry.insert(0,str(student.marks.get("math",0)))
            science_entry.delete(0,tk.END);science_entry.insert(0,str(student.marks.get("science",0)))
        else:
            current_student["obj"]=None;search_results_label.config(text="Not found")
    def update_marks():
        if current_student["obj"] is None:messagebox.showerror("Error","No student selected");return
        try:
            eng=float(english_entry.get());math=float(math_entry.get());sci=float(science_entry.get())
            student=current_student["obj"]
            student.marks["english"]=eng;student.marks["math"]=math;student.marks["science"]=sci
            messagebox.showinfo("Success","Marks updated")
        except ValueError:messagebox.showerror("Error","Enter valid numbers")
    def add_student():
        name=new_name_entry.get().strip();student_id=new_id_entry.get().strip();grade=new_grade_entry.get().strip()
        if not name or not student_id or not grade:messagebox.showerror("Error","All fields required");return
        if school_instance.find_student(name):messagebox.showerror("Error","Student exists");return
        new_student=Student(name,student_id,grade);school_instance.add_student(new_student)
        messagebox.showinfo("Success","Student added")
    def view_students():
        students=school_instance.get_all_students()
        if not students:messagebox.showinfo("Info","No students found");return
        student_list="\n".join([f"{s.name} (ID: {s.student_id})" for s in students])
        messagebox.showinfo("All Students",student_list)
    def save_data():
        school_instance.save_data();messagebox.showinfo("Saved","Data saved")
    tk.Button(window,text="Search",command=search_student).grid(row=0,column=2,padx=5)
    tk.Button(window,text="Add",command=add_student).grid(row=4,column=2,padx=5)
    tk.Button(window,text="Update",command=update_marks).grid(row=8,column=0,padx=5)
    tk.Button(window,text="Save",command=save_data).grid(row=8,column=1,padx=5)
    tk.Button(window,text="View All",command=view_students).grid(row=8,column=2,padx=5)
    tk.Button(window,text="Exit",command=window.destroy).grid(row=9,column=1,padx=5)
    window.mainloop()
