from database.db import Database

class departmentService:
    def __init__(self):
        self.db=Database()
        self.db.connect()


    def department_menu(self):
        while True:
            print("\n========department menu=========\n")
            print("1.add department")
            print("2.view department")
            print("3.update department")
            print("4.delete department")
            print("5.back")

            print("*"*40)

            choice=int(input("enter your choice  :"))

            if choice==1:
                self.add_department()
            if choice==2:
                self.view_department()
            if choice==3:
                self.update_department()
            if choice==4:
                self.delete_department()  
            if choice==5:
                break 


    def add_department(self):

        department_name=input("enter department name")
        department_head=input("enter your deaprtment haed")
        location=input("enter location")
        

        query="""insert into department
        (department_name,department_head,location)
        values(%s,%s,%s)
        """

        values=(
            department_name,
            department_head,
            location,
            
        )

        self.db.cursor.execute(
            query,values
            
        )

        self.db.conn.commit()

        print("departmemnt added succesfully")

    def view_department(self):

        query="select*from department"

        self.db.cursor.execute(query)

        department_employee=self.db.cursor.fetchall()

        if not department_employee:
            print("\n no department found")

        print("\n*******department list******\n")
        for dep in department_employee:
         print(f"id                   :{dep[0]}")
         print(f"department_name      :{dep[1]}")
         print(f"department_head      :{dep[2]}")
         print(f"location             :{dep[3]}")
         print("*" * 40)

    def update_department(self):
        dep_id=int(input("enter your department id :"))

        query="select * from department where id=%s"

        self.db.cursor.execute(query,(dep_id,))

        department=self.db.cursor.fetchone()

        if not department:
            print("department not found")
            return
        
        print("\n current department details")
        print(department)

        department_name=input("enter new department_name")
        department_head=input("enter new department_head")
        location=input("enter new location")

        update_query="""update department
        set department_name=%s,
            department_head=%s,
            location=%s
        where id =%s
        """

        values=(
            department_name,
            department_head,
            location,
            dep_id
        )

        self.db.cursor.execute(update_query,values)
        self.db.conn.commit()
        print("department update succesfull")

    def delete_department(self):
        dep_id=input("enter department id: ")
        query="""select * from department where id=%s"""

        self.db.cursor.execute(query, (dep_id,))
        department=self.db.cursor.fetchone()

        if not department:
            print("department not found")
            return 
        
        confirm=input("are you sure you want delete employee (yes/no):")
        if confirm=="yes":
            delete_query="""delete from department where id=%s"""
            self.db.cursor.execute(delete_query,(dep_id,))
            self.db.conn.commit()
            print("department delete successfully")
        else:
            print("back")
    

