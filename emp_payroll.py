# PRACTICE PAPER 2 — Employee Payroll System

# Easy (10 Marks)

# Q1. Create Employee class with constructor (5)
# Employee ID • Name • Salary

# Q2. Create object and display employee details (5)
# Moderate (25 Marks)
# Q3. Implement Getter and Setter for Salary (5)

# Q4. Calculate Net Salary using methods (5)

# Q5. Create Department class to store multiple employees (5)

# Q6. Handle invalid salary using Exception Handling (5)

# Q7. Use file operation to store employee records and read them (5)
# Difficult (15 Marks)
# Q8. Create salary.py module and import it for salary calculation (5)

# Q9. Implement Employee and Manager inheritance and override salary calculation method (5)

# Q10. Create a thread for payroll report generation using sleep() and join() (5)




# Q1
import threading
import time
import salary
class employee:
    def __init__(self,id,name,salary):
        self.id=id
        self.name=name
        self.salary=salary
        self.__salary=salary

# Q6

    def check_sal(self):
        if self.salary<0:
            raise ValueError("invalid salary")
            

# Q3

    def get_sal(self):
        return self.__salary

    def set_sal(self,salary):
        self.__salary=salary

# Q4
    # transfered in module
    
     # Q2
    def display(self):
        print("employee ID: ",self.id)
        print("employee Name: ",self.name)
        print("employee salary: ",self.__salary)

    def tot_sal(self):
        print("total salary: ",self.__salary)


        # Q10

    def report(self):
        print("generating report....")

        time.sleep(5)

        print("payroll generated")
        print("name: ",self.name,"salary: ",self.salary)
        
        
class department:
    def __init__(self,dept_nm):
        self.dept_nm=dept_nm
        self.employees=[]

    def add_emp(self,employee):
        self.employees.append(employee)

    def show_emp(self):
        print("department: ",self.dept_nm)

        for employee in self.employees:
            employee.display()
            

# Q9
class Manager(employee):
    def tot_sal(self):
        print("total salary of manager: ",self.salary*100)






# ===============MAIN PROGRAM ================
try: 
    e1=employee(101,"mahi",500000)
    e2=employee(102,"neha",600000)
    e1.check_sal()
    e2.check_sal()


except ValueError as v:
    print("error -> ",v)
e1.display()

print("old salary: ",e1.get_sal())

e1.set_sal(700000)

print("updated salary: ",e1.get_sal())

e1.display()

print("Net salary: ",salary.calc_net(700000))

d1=department("IT")
d1.add_emp(e1)
d1.add_emp(e2)
d1.show_emp()

m1=Manager(301,"dev",900000)


e1.tot_sal()
m1.tot_sal()

# Q7:
# writing
with open("emp.txt","w") as f:
    f.write("emp_id: "+(str(e1.id))+"emp_name: "+e1.name+"emp_salary: "+(str(e1.salary))+"\n")
    f.write("emp_id: "+(str(e2.id))+"emp_name: "+e2.name+"emp_salary: "+(str(e2.salary))+"\n")

f.close()

# reading

with open("emp.txt","r") as f:
    print(f.read())

f.close()



t1=threading.Thread(target=e1.report)
t1.start()
t1.join()

