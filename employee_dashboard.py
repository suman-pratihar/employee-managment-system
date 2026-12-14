from database.db import Database

class EmployeeDashboard:
    def __init__(self,employee_id):
        self.db=Database()
        self.db.connect()
        self.employee_id =employee_id

    def employee_personal_menu(self):
        while True:
            print("\n***********employee dashboard********\n")
            print("1. my profile")
            print("2. my attendance")
            print("3. apply leave")
            print("4. my leave status")
            print("5. change password")

            print("*"*40)

            choice=input("enter your choice: ")
            if choice=="1":
                self.my_profile()

            elif choice=="2":
                self.my_attandance()

            elif choice=="3":
                pass
                
            elif choice=="4":
                pass

            elif choice=="5":
                pass

            elif choice=="6":
                print("logout succesfully")

            else:
                print("invaild choice")
                
    def my_profile(self):
           
        query="""select 
            e.id,
            e.name,
            e.age,
            d.department_name,
            d.department_head,
            d.location,
            e.salary,
            e.email,
            e.phone,
            e.joining_date,
            e.employee_username
        FROM employee e
        JOIN department d
            ON e.department_id = d.id
        WHERE e.id = %s"""
           
        self.db.cursor.execute(query,(self.employee_id,))
        employee= self.db.cursor.fetchone()
                

        if not employee:
            print("\nEmployee Not Found!")
            return

        print("\n========== MY PROFILE ==========\n")

        print(f"Employee ID     : {employee[0]}")
        print(f"Name            : {employee[1]}")
        print(f"Age             : {employee[2]}")
        print(f"Department      : {employee[3]}")
        print(f"Department Head : {employee[4]}")
        print(f"Location        : {employee[5]}")
        print(f"Salary          : {employee[6]}")
        print(f"Email           : {employee[7]}")
        print(f"Phone           : {employee[8]}")
        print(f"Joining Date    : {employee[9]}")
        print(f"Username        : {employee[10]}")
        print("-" * 50)
    
    def my_attandance(self):
        query="""select 
                 attendance_date,
                 status
                 from attendance
                 where employee_id=%s 
                 order by attendance_date"""
        
        self.db.cursor.execute(query,(self.employee_id,))
        record=self.db.cursor.fetchall()

        if not record:
            print("attendance record not found")
            return
        
        print("\n*********my attendance**********\n")

        present=0
        absent=0
        leave=0

        for row in record:
            print(f"date    :{row[0]}")
            print(f"status  :{row[1]}")
            print("*"*40)
        
        
            status = row[1].strip().lower()

            if row[1]=="Present":
             present+=1
            elif row[1]=="Absent":
             absent+=1
            elif row[1]=="Leave":
             leave+=1
    
        total=present+leave+absent

        print("\n========== SUMMARY ==========")
        print(f"Total Days   : {total}")
        print(f"Present      : {present}")
        print(f"Absent       : {absent}")
        print(f"Leave        : {leave}")
                                  