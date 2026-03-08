# created this branch for review comments.


FILE_NAME="students.txt"
def menu():
    print("Student Management System")
    print("1: Add Student")
    print("2: View Student")
    print("3: Search Student")
    print("4: Update Student")
    print("5: Delete Student")
    print("6: Exit")

def add_student():
        id=input("enter student ID: ")
        name=input("enter student Name: ")
        age=input("enter Age: ")
        course=input("enter course: ")

        with open(FILE_NAME,"a") as file: file.write(f"{id},{name},{age},{course}\n")

        return "Student Added Successfully"
    
def view_students():
        try:
            with open(FILE_NAME,"r")as file: students=file.readlines()
            if not students:
                return "No Students found"
            print("......Student List.....")   
            for student in students:
                id,name,age,course=student.strip().split(",")
                print(f"ID: {id},Name: {name},Age: {age},Course: {course}")
                
        except FileNotFoundError:
         return "File not found"
        
def search_student():
        search_id=("Enter student ID to search: ")
        try:
            with open(FILE_NAME,"r")as file:
             for student in file:id,name,age,course=student.strip().split(",")  
            if id==search_id:
             return f"Student found: {id}, {name}, {age}, {course}"
            return "Student Not Found"
        except FileNotFoundError:
         return"File not found"

def update_student():  
        update_id=input("Enter student ID to Update: ")
        updated_list=[]

        with open(FILE_NAME,"r") as file: 
            for student in file:id,name,age,course=student.strip().split(",")
            if id==update_id:
                print("Enter a New Details")
                name=input("New Name: ")
                age=input("New Age: ")
                course=input("New Course: ")
                updated_list.append(f"{id},{name},{age},{course}\n")
            else:
             updated_list.append(student)
            with open(FILE_NAME,"w") as file: file.writelines(updated_list)

        return "Student Updated Successfully"
    
def delete_student():
        delete_id=input("Enter Student ID to Delete: ")
        remaining_students=[]

        with open(FILE_NAME,"r")as file:
            for student in file: id,name,age,course=student.strip().split(",")

            if id==delete_id:
                remaining_students.append(student)
                with open(FILE_NAME,"w") as file: file.writelines(remaining_students)

                return "Student Deleted Successfully"
            
def main():
        while True:
            menu()
            choice= input("Enteryour choice: ")

            if choice=="1":
                print(add_student())

            elif choice=="2":
                print(view_students())

            elif choice=="3":
                print(search_student())

            elif choice=="4":
                print(update_student())

            elif choice=="5":
                print(delete_student())

            elif choice=="6":
                print("Exiting")
                break
            else:
                print("Invalid choice")

if __name__=="__main__":
        main()

