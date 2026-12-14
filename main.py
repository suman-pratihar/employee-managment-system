from services.authentication_service import AuthService
from services.employee_service import EmployeeService
from services.department_service import departmentService
from services.Attendance_report import attendanceService
from services.Attendance_report import  attendanceReport
from services.employee_dashboard import EmployeeDashboard

def main():

    auth = AuthService()
    emp = EmployeeService()
    dep = departmentService()
    att=attendanceService()
    att_report=attendanceReport()
    

    while True:
            
            print("\n=============EMPLOYEE MANAGEMENT SYSTEM==============\n")
            

            print("1.admin login")
            print("2.employee login")
            print("3.exit")

            print("*"*40)


            choice=input("please enter your choice  :")

            if choice=="1":
                 if auth.admin_login():

                   while True:

                        print("\n====================================")
                        print(" EMPLOYEE MANAGEMENT SYSTEM ")
                        print("====================================")
                        print("1. Employee Management")
                        print("2. Department Management")
                        print("3. attendance service")
                        print("4. attendance report")
                        print("5. change password")
                        print("6. Logout")
                        
                        print("*"*40)
                    
                        choice = input("Enter Your Choice: ")

                        if choice == "1":
                            emp.employee_menu()

                        elif choice == "2":
                            dep.department_menu()

                        elif choice =="3":
                            att.attendance_menu()

                        elif choice =="4":
                            att_report.attendance_report_menu()

                        elif choice=="5":
                            auth.change_password()

                        elif choice == "6":
                            print("Logout Successful!")
                            break

                        else:
                             print("Invalid Choice!")
            
            
                            
            elif choice =="2":
               
              emp_id = auth.employee_login()

              if emp_id:
                dash = EmployeeDashboard(emp_id)
                dash.employee_personal_menu()

            elif choice=="3":
                 print("Thank you")
                 break

            else:
                print("Invaild choice")

if __name__ == "__main__":
    main()