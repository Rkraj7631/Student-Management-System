import json
import os

class Student:
    def __init__(self,name,roll,marks):
        self.name=name
        self.roll=roll
        self.marks=marks

    def to_dict(self):
        return{
            "name":self.name,
            "roll":self.roll,
            "marks":self.marks
            }

class StudentManager:
    def __init__(self,filename="student.json"):
        self.filename=filename
        self.students=[]
        self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename,"r")as f:
                self.students=json.load(f)

        else:
            self.students=[]

    def save_data(self):
        with open(self.filename,"w")as f:
            json.dump(self.students,f,indent=4)

    def add_student(self):
        name=input("Enter Name : ")
        roll=int(input("Enter Roll : "))
        marks=int(input("Enter Marks : "))

        student=Student(name,roll,marks)
        self.students.append(student.to_dict())
        self.save_data()
        print("Student Added Successfully")

    def view_student(self):
        if not self.students:
            print("No students found")
            return
        for s in  self.students:
            print(f"Name:{s["name"]},Roll:{s["roll"]},marks:{s["marks"]}")

    def search_student(self):
        roll=int(input("Enter Roll no to search : "))
        for s in self.students:
            if s["roll"]==roll:
                print("found",s)
                return
        print("Student Not found")

    def update_student(self):
        roll=int(input("Enter Roll no to update"))
        for s in self.students:
            if s["roll"]==roll:
                s["name"]=input("Enter New Name")
                s["marks"]=int(input("Enter new marks"))
                self.save_data()
                print("update Successfully")
                return
        print("Student not found")

    def delete_student(self):
        roll=int(input("Enter roll no for delete"))
        for s in self.students:
            if s["roll"]==roll:
                self.students.remove(s)
                self.save_data()
                print("Delete Successfully")
                return
        print("Student Not found")

def main():
    manager=StudentManager()

    while True:
        print("\n---Student Management System")
        print("1. Add student")
        print("2. View students")
        print("3. search students")
        print("4. update students")
        print("5. delete students")
        print("6. Exit")

        choice= int(input("Enter Choice"))
        if choice==1:
            manager.add_student()

        elif choice==2:
            manager.view_student()

        elif choice==3:
            manager.search_student()

        elif choice==4:
            manager.update_student()

        elif choice==5:
            manager.delete_student()

        elif choice==6:
            print("Exiting...")
            break
        else:
            print("Invalid Choice")

if __name__ == "__main__":
    main()
















        
