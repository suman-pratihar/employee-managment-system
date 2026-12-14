from database.db import Database

class AuthService:

    def __init__(self):
        self.db = Database()
        self.db.connect()

    def admin_login(self):
      while True:
        username = input("Enter Username: ")
        password = input("Enter Password: ")

        query = """
        SELECT * FROM admin
        WHERE user_name = %s AND admin_password = %s
        """

        self.db.cursor.execute(query, (username, password))

        admin = self.db.cursor.fetchone()

        if admin:
            print("\n Login Successful\n")
            return True
        else:
            print("\n Invalid Username or Password\n")
        

    def employee_login(self):

        username = input("Enter Username: ")
        password = input("Enter Password: ")

        query = """
        SELECT id, name
        FROM employee
        WHERE employee_username = %s
        AND employee_password = %s
        """

        self.db.cursor.execute(query, (username, password))
        employee = self.db.cursor.fetchone()

        if employee:
            print(f"\nWelcome {employee[1]}")
            return employee[0]

        print("Invalid Username or Password!")
        return None
        
    def change_password(self):

        username = input("Enter Username: ")
        old_password = input("Enter Old Password: ")

        query = """
        SELECT * FROM admin
        WHERE user_name = %s AND admin_password = %s
        """

        self.db.cursor.execute(query, (username, old_password))
        admin = self.db.cursor.fetchone()

        if not admin:
            print("Invalid Username or Old Password!")
            return

        new_password = input("Enter New Password: ")
        confirm_password = input("Confirm New Password: ")

        if new_password != confirm_password:
            print("Password does not match!")
            return

        update_query = """
        UPDATE admin
        SET admin_password = %s
        WHERE user_name = %s
        """

        self.db.cursor.execute(update_query, (new_password, username))
        self.db.conn.commit()

        print("\nPassword Changed Successfully!")
            
           
        

