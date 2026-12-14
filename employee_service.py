from database.db import Database

class EmployeeService:
    def __init__(self):
        self.db = Database()
        self.db.connect()

    def employee_menu(self):

     while True:

        print("\n========== EMPLOYEE MENU ==========")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Search Employee")
        print("6. Back")

        print("*"*40)

        choice = input("Enter Your Choice: ")

        if choice == "1":
            self.add_employee()

        elif choice == "2":
            self.view_employees()

        elif choice == "3":
            self.update_employee()

        elif choice == "4":
            self.delete_employee()

        elif choice == "5":
            self.search_employee()

        elif choice == "6":
            break

        else:
            print("Invalid Choice!")

    def add_employee(self):
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        self.db.cursor.execute("select id,department_name from department ")
        department=self.db.cursor.fetchall()

        print("\n********chose your department******\n")
        for dep in department:
            print(f"{dep[0]}.{dep[1]}")
        print("*"*20)
        department_id=int(input("enter your department id : "))
        salary = float(input("Enter Salary: "))
        email = input("Enter Email: ")
        phone = input("Enter Phone: ")
        joining_date = input("Enter Joining Date (YYYY-MM-DD): ")
        employee_username=input("enter user name :")
        

        query = """
        INSERT INTO employee
        (name, age, department_id, salary, email, phone, joining_date,employee_username)
        VALUES (%s, %s, %s, %s, %s, %s, %s,%s)
        """

        values = (
            name,
            age,
            department_id,
            salary,
            email,
            phone,
            joining_date,
            employee_username,
            
            
        )

        self.db.cursor.execute(query, values)
        self.db.conn.commit()
        print("Employee added successfully!")

        
    def view_employees(self):

        query = """SELECT 
                 e.id,
                 e.name,
                 e.age,
                 d.department_name,
                 d.department_head,
                 d.location,
                 e.salary,
                 e.email,
                 e.phone,
                 e.joining_date
                 from employee  e
                 join
                 department  d
                 on e.department_id=d.id
                 """

        self.db.cursor.execute(query) 

        employees = self.db.cursor.fetchall()

        if not employees:
         print("\n No Employee Found!")
        

        print("\n========== EMPLOYEE LIST ==========\n")

        for emp in employees:
         print(f"ID            : {emp[0]}")
         print(f"Name          : {emp[1]}")
         print(f"Age           : {emp[2]}")
         print(f"Department    : {emp[3]}")
         print(f"Department_head: {emp[4]}")
         print(f"location    : {emp[5]}")
         print(f"Salary        : {emp[6]}")
         print(f"Email         : {emp[7]}")
         print(f"Phone         : {emp[8]}")
         print(f"Joining Date  : {emp[9]}")
         print("-" * 40)


    def update_employee(self):

        emp_id = int(input("Enter Employee ID to Update: "))

        query = """
        SELECT
            e.id,
            e.name,
            e.age,
            d.department_name,
            d.department_head,
            d.location,
            e.salary,
            e.email,
            e.phone,
            e.joining_date
        FROM employee e
        JOIN department d
            ON e.department_id = d.id
        WHERE e.id = %s
        """

        self.db.cursor.execute(query, (emp_id,))
        employee = self.db.cursor.fetchone()

        if not employee:
            print("Employee Not Found!")
            return

        print("\n========== CURRENT DETAILS ==========")
        print(f"ID              : {employee[0]}")
        print(f"Name            : {employee[1]}")
        print(f"Age             : {employee[2]}")
        print(f"Department      : {employee[3]}")
        print(f"Department Head : {employee[4]}")
        print(f"Location        : {employee[5]}")
        print(f"Salary          : {employee[6]}")
        print(f"Email           : {employee[7]}")
        print(f"Phone           : {employee[8]}")
        print(f"Joining Date    : {employee[9]}")

        print("\nAvailable Fields:")
        print("name")
        print("age")
        print("department")
        print("salary")
        print("email")
        print("phone")
        print("joining_date")

        fields = input(
            "\nEnter Fields to Update (comma separated): "
        ).lower().split(",")

        update_fields = []
        values = []

        for field in fields:

            field = field.strip()

            if field == "name":
                value = input("Enter New Name: ")
                update_fields.append("name=%s")
                values.append(value)

            elif field == "age":
                value = int(input("Enter New Age: "))
                update_fields.append("age=%s")
                values.append(value)

            elif field == "department":

                self.db.cursor.execute(
                    "SELECT id, department_name FROM department"
                )

                departments = self.db.cursor.fetchall()

                print("\nAvailable Departments")

                for dep in departments:
                    print(f"{dep[0]}. {dep[1]}")

                value = int(input("Enter Department ID: "))
                update_fields.append("department_id=%s")
                values.append(value)

            elif field == "salary":
                value = float(input("Enter New Salary: "))
                update_fields.append("salary=%s")
                values.append(value)

            elif field == "email":
                value = input("Enter New Email: ")
                update_fields.append("email=%s")
                values.append(value)

            elif field == "phone":
                value = input("Enter New Phone: ")
                update_fields.append("phone=%s")
                values.append(value)

            elif field == "joining_date":
                value = input("Enter New Joining Date (YYYY-MM-DD): ")
                update_fields.append("joining_date=%s")
                values.append(value)

            else:
                print(f"Invalid field: {field}")

        if not update_fields:
            print("No valid fields selected!")
            return

        query = f"""
        UPDATE employee
        SET {', '.join(update_fields)}
        WHERE id=%s
        """

        values.append(emp_id)

        self.db.cursor.execute(query, tuple(values))
        
        self.db.conn.commit()
        
        print("\nEmployee Updated Successfully!")

            
    def delete_employee(self):

        emp_id = int(input("Enter Employee ID to delete: "))

        query="select * from employee where id =%s"

        self.db.cursor.execute(query,(emp_id,))
        employee =self.db.cursor.fetchone()

        if not employee:
            print ("employee not found")
            return
        
        confirm=input("are you sure you want delete employee (yes/no):")
        if confirm =="yes":
            delete_query="delete from employee where id=%s"
            self.db.cursor.execute(delete_query,(emp_id,))   
            self .db.conn.commit()
            print("employee delete succesful")  
        else: 
            print("back") 

    def search_employee(self):

        emp_id = int(input("enter employee id to search: "))

        query="select * from employee where id = %s"

        self .db.cursor.execute(query,(emp_id,))
        employee=self.db.cursor.fetchone()
    
        if employee:
            print("\n========== EMPLOYEE LIST ==========\n")

            
            print(f"ID            : {employee[0]}")
            print(f"Name          : {employee[1]}")
            print(f"Age           : {employee[2]}")
            print(f"Department    : {employee[3]}")
            print(f"Salary        : {employee[4]}")
            print(f"Email         : {employee[5]}")
            print(f"Phone         : {employee[6]}")
            print(f"Joining Date  : {employee[7]}")

        else:
            print("employee not found")    
