
import json
marks = [ ]

def save_files():
   with open("students.json","w") as file:
    json.dump(marks,file,indent=4)
    

def load_data():
    try:
       with open("students.json","r") as file:
        data=json.load(file)
        marks.clear()
        marks.extend(data)
    except FileNotFoundError:
        print("file does not exist")
    except json.JSONDecodeError:
        print("students.json contains invalid data")

def view_student(marks):
    if not marks:
        print("the students list is empty")
        return
    for mark in marks:
        print(f"name:{mark['name']}, marks :{mark['marks']}")
    

def add_student():
    a = input("enter the name of the student:") 
    a = a.strip()

    if not a:
        print("Name cannot be empty")
        return
    for mark in marks :
        if a == mark['name']:
            print("student already exist")
            return
    try : 
        b = int(input("enter the marks obtained by the student:"))
        if b>100 or b<0 :
            print("plase enter a nuber between 0 and 100")
        else:
            new = {
                   "name":a,
                   "marks":b
                }
            marks.append(new)
            save_files()
    except ValueError :
        print("marks cannot be in alphabets")

def calculate_average():
    total = 0
    if not marks:
            print("the list is empty")
            return
    for mark in marks:
        total += mark['marks']
    average = total/len(marks)
    print(f"{average:.2f}")

def find_topper():
    if not marks :
        print("list is empty")
        return
    high = marks[0]["marks"]
    stu = marks[0]["name"]
    for mark in marks :
        if mark['marks'] > high:
            high = mark['marks']
            stu = mark['name']
    print("highest:",stu,":",high)

def search_student():
    if not marks:
        print("the student list is empty")
        return
    found = False
    search=input("enter the name of the student").strip()
    for mark in marks:
        if mark['name']==search:
            print(mark['name'])
            print(mark['marks'])
            found = True
            print("student found successfully")
            break
    if not found:
       print("student does not exist")

def update_marks():
    if not marks:
        print("students list is empty")
        return
    try:
        new_name=input("enter the name of the student").strip()
        new_mark=int(input("enter the new mark"))
        if new_mark < 0 or new_mark > 100:
                        print("marks must be between 0 and 100")
                        return   
        found=False
        for mark in marks:
            if mark['name']==new_name:
                mark['marks']=new_mark
                found=True
                save_files()
                print("marks updated successfully")
                break
        if not found:
            print("student does not exist")
    except ValueError:
        print("mark must be a number")

def delete_student():
    if not marks:
        print("students list is empty")
        return
    unwanted=input("enter the name of the student").strip()
    student_to_delete=None
    for student in marks:
        if student['name']==unwanted:
            student_to_delete=student
            break
    if student_to_delete is not None:
        marks.remove(student_to_delete)
        save_files()
        print("student deleted successfully")
    else:
        print("no matching student found")
   

load_data()
while True:
    print("1.view student")
    print("2.add student")
    print("3.calculate average")
    print("4.find topper ")
    print("5.search student")
    print("6.update marks")
    print("7.delete student")
    print("8.exit")
    choice = input("select the operation you want to perform")
    if choice == "1":
        view_student(marks)
    elif choice == "2":
        add_student()
    elif choice == "3":
        calculate_average()
    elif choice == "4":
        find_topper()
    elif choice=="5":
        search_student()
    elif choice=="6":
        update_marks()
    elif choice=="7":
        delete_student()
    elif choice =="8":
        break
    else :
        print("select from the option given only")