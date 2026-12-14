from  database.db import Database

class attendanceService:
    def __init__(self):
        self.db=Database()
        self.db.connect()

    def attendance_menu(self):
        while True:

            print("\n========== ATTENDANCE MENU ==========")
            print("1. Mark Attendance")
            print("2. View Attendance")
            print("3. Search Attendance")
            print("4. Back")

            print("*"*40)

            choice = input("Enter Your Choice: ")

            if choice == "1":
                self.mark_attendance()

            elif choice == "2":
                self.view_attendance()

            elif choice == "3":
                self.search_attendance()

            elif choice == "4":
                break

            else:
                print("Invalid Choice!")


    def mark_attendance(self):

        self.db.cursor.execute("""
        SELECT
            e.id,
            e.name,
            d.department_name
        FROM employee e
        JOIN department d
        ON e.department_id = d.id
        ORDER BY e.id
        """)

        employees = self.db.cursor.fetchall()

        if not employees:
            print("No Employee Found!")
            return

        print("\n========== EMPLOYEE LIST ==========\n")

        for emp in employees:
            print(f"{emp[0]}. {emp[1]} ({emp[2]})")

        employee_id = int(input("\nEnter Employee ID: "))

        attendance_date = input(
            "Enter Attendance Date (YYYY-MM-DD): "
        )

        print("\nChoose Attendance Status")
        print("1. Present")
        print("2. Absent")
        print("3. Leave")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            status = "Present"

        elif choice == "2":
            status = "Absent"

        elif choice == "3":
            status = "Leave"

        else:
            print("Invalid Choice!")
            return

        query = """
        INSERT INTO attendance
        (employee_id, attendance_date, status)
        VALUES (%s, %s, %s)
        """

        values = (
            employee_id,
            attendance_date,
            status
        )

        self.db.cursor.execute(query, values)
        self.db.conn.commit()

        print("\nAttendance Marked Successfully!")

    def view_attendance(self):

        query = """
        SELECT
            a.id,
            e.name,
            d.department_name,
            a.attendance_date,
            a.status
        FROM attendance a
        JOIN employee e
            ON a.employee_id = e.id
        JOIN department d
            ON e.department_id = d.id
        ORDER BY a.attendance_date DESC, e.id;
        """

        self.db.cursor.execute(query)
        records = self.db.cursor.fetchall()

        if not records:
            print("\nNo Attendance Record Found!")
            return

        print("\n========== ATTENDANCE LIST ==========\n")

        for row in records:
            print(f"Attendance ID : {row[0]}")
            print(f"Employee Name : {row[1]}")
            print(f"Department    : {row[2]}")
            print(f"Date          : {row[3]}")
            print(f"Status        : {row[4]}")
            print("-" * 40)

    def search_attendance(self):

        while True:

            print("\n========== SEARCH ATTENDANCE ==========")
            print("1. Search by Employee ID")
            print("2. Search by Date")
            print("3. Back")

            choice = input("Enter Your Choice: ")

            if choice == "1":

                emp_id = int(input("Enter Employee ID: "))

                query = """
                SELECT
                    a.id,
                    e.name,
                    d.department_name,
                    a.attendance_date,
                    a.status
                FROM attendance a
                JOIN employee e
                ON a.employee_id = e.id
                JOIN department d
                ON e.department_id = d.id
                WHERE e.id = %s
                ORDER BY a.attendance_date;
                """

                self.db.cursor.execute(query, (emp_id,))
                records = self.db.cursor.fetchall()

            elif choice == "2":

                attendance_date = input("Enter Date (YYYY-MM-DD): ")

                query = """
                SELECT
                    a.id,
                    e.name,
                    d.department_name,
                    a.attendance_date,
                    a.status
                FROM attendance a
                JOIN employee e
                ON a.employee_id = e.id
                JOIN department d
                ON e.department_id = d.id
                WHERE a.attendance_date = %s
                ORDER BY e.name;
                """

                self.db.cursor.execute(query, (attendance_date,))
                records = self.db.cursor.fetchall()

            elif choice == "3":
                break

            else:
                print("Invalid Choice!")
                continue

            if not records:
                print("\nNo Record Found!")
                continue

            print("\n========== SEARCH RESULT ==========\n")

            for row in records:
                print(f"Attendance ID : {row[0]}")
                print(f"Employee Name : {row[1]}")
                print(f"Department    : {row[2]}")
                print(f"Date          : {row[3]}")
                print(f"Status        : {row[4]}")
                print("-" * 40)

class attendanceReport:

    def __init__(self):
        self.db = Database()
        self.db.connect()


    def attendance_report_menu(self):

        while True:

            print("\n========== ATTENDANCE REPORT ==========")
            print("1. Daily Report")
            print("2. Monthly Report")
            print("3. Employee-wise Report")
            print("4. Department-wise Report")
            print("5. Custom Date Range Report")
            print("6. Back")

            choice = input("Enter Your Choice: ")

            if choice == "1":
                self.daily_report()

            elif choice == "2":
                self.monthly_report()

            elif choice == "3":
                self.employee_report()

            elif choice == "4":
                self.department_report()

            elif choice == "5":
                self.custom_report()

            elif choice == "6":
                break

            else:
                print("Invalid Choice!")

    def daily_report(self):

        attendance_date = input("Enter Date (YYYY-MM-DD): ")

        query = """
        SELECT
            COUNT(*) AS total,
            COUNT(CASE WHEN status = 'Present' THEN 1 END) AS present,
            COUNT(CASE WHEN status = 'Absent' THEN 1 END) AS absent,
            COUNT(CASE WHEN status = 'Leave' THEN 1 END) AS leave_count
        FROM attendance
        WHERE attendance_date = %s
        """

        self.db.cursor.execute(query, (attendance_date,))
        report = self.db.cursor.fetchone()

        print("\n========== DAILY ATTENDANCE REPORT ==========\n")
        print(f"Date            : {attendance_date}")
        print(f"Total Employees : {report[0]}")
        print(f"Present         : {report[1]}")
        print(f"Absent          : {report[2]}")
        print(f"Leave           : {report[3]}")

        print("\n========== EMPLOYEE DETAILS ==========\n")

        query = """
        SELECT
            e.name,
            d.department_name,
            a.status
        FROM attendance a
        JOIN employee e
            ON a.employee_id = e.id
        JOIN department d
            ON e.department_id = d.id
        WHERE a.attendance_date = %s
        ORDER BY e.name
        """

        self.db.cursor.execute(query, (attendance_date,))
        employees = self.db.cursor.fetchall()

        if not employees:
            print("No Attendance Record Found!")
            return

        for emp in employees:
            print(f"Employee   : {emp[0]}")
            print(f"Department : {emp[1]}")
            print(f"Status     : {emp[2]}")
            print("-" * 40)


    def monthly_report(self):

        month = int(input("Enter Month (1-12): "))
        year = int(input("Enter Year: "))

        query = """
        SELECT
            COUNT(*) AS total,
            COUNT(CASE WHEN status = 'Present' THEN 1 END) AS present,
            COUNT(CASE WHEN status = 'Absent' THEN 1 END) AS absent,
            COUNT(CASE WHEN status = 'Leave' THEN 1 END) AS leave_count
        FROM attendance
        WHERE EXTRACT(MONTH FROM attendance_date) = %s
        AND EXTRACT(YEAR FROM attendance_date) = %s
        """

        self.db.cursor.execute(query, (month, year))
        report = self.db.cursor.fetchone()

        print("\n========== MONTHLY ATTENDANCE REPORT ==========\n")
        print(f"Month           : {month}")
        print(f"Year            : {year}")
        print(f"Total Records   : {report[0]}")
        print(f"Present         : {report[1]}")
        print(f"Absent          : {report[2]}")
        print(f"Leave           : {report[3]}")

        query = """
        SELECT
            e.name,
            d.department_name,
            COUNT(CASE WHEN a.status='Present' THEN 1 END) AS present,
            COUNT(CASE WHEN a.status='Absent' THEN 1 END) AS absent,
            COUNT(CASE WHEN a.status='Leave' THEN 1 END) AS leave_count
        FROM attendance a
        JOIN employee e
            ON a.employee_id = e.id
        JOIN department d
            ON e.department_id = d.id
        WHERE EXTRACT(MONTH FROM a.attendance_date) = %s
        AND EXTRACT(YEAR FROM a.attendance_date) = %s
        GROUP BY e.name, d.department_name
        ORDER BY e.name
        """

        self.db.cursor.execute(query, (month, year))
        employees = self.db.cursor.fetchall()

        if not employees:
            print("\nNo Attendance Record Found!")
            return

        print("\n========== EMPLOYEE MONTHLY SUMMARY ==========\n")

        for emp in employees:
            print(f"Employee   : {emp[0]}")
            print(f"Department : {emp[1]}")
            print(f"Present    : {emp[2]}")
            print(f"Absent     : {emp[3]}")
            print(f"Leave      : {emp[4]}")
            print("-" * 40)

    def employee_report(self):

        emp_id = int(input("Enter Employee ID: "))
        from_date = input("Enter From Date (YYYY-MM-DD): ")
        to_date = input("Enter To Date (YYYY-MM-DD): ")

        query = """
        SELECT
            e.name,
            d.department_name,
            COUNT(CASE WHEN a.status='Present' THEN 1 END) AS present,
            COUNT(CASE WHEN a.status='Absent' THEN 1 END) AS absent,
            COUNT(CASE WHEN a.status='Leave' THEN 1 END) AS leave_count,
            COUNT(*) AS total_days
        FROM attendance a
        JOIN employee e
            ON a.employee_id = e.id
        JOIN department d
            ON e.department_id = d.id
        WHERE a.employee_id = %s
        AND a.attendance_date BETWEEN %s AND %s
        GROUP BY e.name, d.department_name
        """

        self.db.cursor.execute(query, (emp_id, from_date, to_date))
        report = self.db.cursor.fetchone()

        if not report:
            print("\nNo Attendance Record Found!")
            return

        percentage = (report[2] / report[5]) * 100 if report[5] > 0 else 0

        print("\n========== EMPLOYEE ATTENDANCE REPORT ==========\n")
        print(f"Employee Name : {report[0]}")
        print(f"Department    : {report[1]}")
        print(f"From Date     : {from_date}")
        print(f"To Date       : {to_date}")
        print(f"Present       : {report[2]}")
        print(f"Absent        : {report[3]}")
        print(f"Leave         : {report[4]}")
        print(f"Total Days    : {report[5]}")
        print(f"Attendance %  : {percentage:.2f}%")

    def department_report(self):

        self.db.cursor.execute("""
        SELECT id, department_name
        FROM department
        ORDER BY id
        """)

        departments = self.db.cursor.fetchall()

        if not departments:
            print("No Department Found!")
            return

        print("\n========== DEPARTMENT LIST ==========\n")

        for dep in departments:
            print(f"{dep[0]}. {dep[1]}")

        department_id = int(input("\nEnter Department ID: "))

        from_date = input("Enter From Date (YYYY-MM-DD): ")
        to_date = input("Enter To Date (YYYY-MM-DD): ")

        query = """
        SELECT
            d.department_name,
            COUNT(DISTINCT e.id) AS total_employee,
            COUNT(CASE WHEN a.status='Present' THEN 1 END) AS present,
            COUNT(CASE WHEN a.status='Absent' THEN 1 END) AS absent,
            COUNT(CASE WHEN a.status='Leave' THEN 1 END) AS leave_count
        FROM department d
        JOIN employee e
            ON d.id = e.department_id
        JOIN attendance a
            ON e.id = a.employee_id
        WHERE d.id = %s
        AND a.attendance_date BETWEEN %s AND %s
        GROUP BY d.department_name
        """

        self.db.cursor.execute(query, (department_id, from_date, to_date))
        report = self.db.cursor.fetchone()

        if not report:
            print("\nNo Attendance Record Found!")
            return

        print("\n========== DEPARTMENT ATTENDANCE REPORT ==========\n")
        print(f"Department      : {report[0]}")
        print(f"Total Employees : {report[1]}")
        print(f"Present         : {report[2]}")
        print(f"Absent          : {report[3]}")
        print(f"Leave           : {report[4]}")

    def custom_report(self):

        from_date = input("Enter From Date (YYYY-MM-DD): ")
        to_date = input("Enter To Date (YYYY-MM-DD): ")

        query = """
        SELECT
            a.id,
            e.name,
            d.department_name,
            a.attendance_date,
            a.status
        FROM attendance a
        JOIN employee e
            ON a.employee_id = e.id
        JOIN department d
            ON e.department_id = d.id
        WHERE a.attendance_date BETWEEN %s AND %s
        ORDER BY a.attendance_date, e.name
        """

        self.db.cursor.execute(query, (from_date, to_date))
        records = self.db.cursor.fetchall()

        if not records:
            print("\nNo Attendance Record Found!")
            return

        print("\n========== CUSTOM ATTENDANCE REPORT ==========\n")
        print(f"From Date : {from_date}")
        print(f"To Date   : {to_date}")

        print("-" * 60)

        for row in records:
            print(f"Attendance ID : {row[0]}")
            print(f"Employee Name : {row[1]}")
            print(f"Department    : {row[2]}")
            print(f"Date          : {row[3]}")
            print(f"Status        : {row[4]}")
            print("-" * 60)

        summary_query = """
        SELECT
            COUNT(*) AS total,
            COUNT(CASE WHEN status='Present' THEN 1 END) AS present,
            COUNT(CASE WHEN status='Absent' THEN 1 END) AS absent,
            COUNT(CASE WHEN status='Leave' THEN 1 END) AS leave_count
        FROM attendance
        WHERE attendance_date BETWEEN %s AND %s
        """

        self.db.cursor.execute(summary_query, (from_date, to_date))
        summary = self.db.cursor.fetchone()

        print("\n========== SUMMARY ==========")
        print(f"Total Records : {summary[0]}")
        print(f"Present       : {summary[1]}")
        print(f"Absent        : {summary[2]}")
        print(f"Leave         : {summary[3]}")
