"""What This Covers:

Dictionary creation

Updating values

Adding new key-value pairs

Looping through dictionaries

Function with simple if/else

Dictionary merging using .update()

Membership decision check using in

Clean formatted output"""

#Create base directory with three employees
employees = {
    101: {"name": "Alice Johnson", "role": "Manager"},
    102: {"name": "Bob Smith", "role": "Analyst"},
    103: {"name": "Carol White", "role": "Developer"}
}

# Print total count
print("Total Employees:", len(employees))


#Update role of ID 102 and add new employee 104
employees[102]["role"] = "Senior Analyst"
employees[104] = {"name": "David Brown", "role": "Intern"}

print("\nUpdated Directory:")
print(employees)


#Print clean roster line by line
print("\nEmployee Roster:")
for emp_id, info in employees.items():
    print(f"{emp_id} - {info['name']} ({info['role']})")


#Function to get role (no nesting)
def get_role(emp_id, data):
    if emp_id in data:
        return data[emp_id]["role"]
    else:
        return "Not Found"


# Show two calls
print("\nRole Lookup:")
print("ID 101:", get_role(101, employees))   # Found
print("ID 999:", get_role(999, employees))   # Not Found


#Merge another department dictionary
new_department = {
    201: {"name": "Eve Black", "role": "HR Manager"},
    202: {"name": "Frank Green", "role": "Accountant"}
}

employees.update(new_department)

print("\nMerged Directory:")
for emp_id, info in employees.items():
    print(f"{emp_id} - {info['name']} ({info['role']})")


#Decision check
target_id = 201

if target_id in employees:
    print("\nEmployee Ready")
else:
    print("\nID Missing")

------------------------------------------------------------------------------------------------------------------

class EmployeeDirectory:
    def __init__(self):
        # Base directory with three employees
        self.employees = {
            101: {"name": "Alice Johnson", "role": "Manager"},
            102: {"name": "Bob Smith", "role": "Analyst"},
            103: {"name": "Carol White", "role": "Developer"}
        }

    # Add or update employee
    def add_or_update_employee(self, emp_id, name, role):
        self.employees[emp_id] = {"name": name, "role": role}

    # Update role only
    def update_role(self, emp_id, new_role):
        if emp_id in self.employees:
            self.employees[emp_id]["role"] = new_role
        else:
            print("Employee not found.")

    # List all employees
    def list_employees(self):
        for emp_id, info in self.employees.items():
            print(f"{emp_id} - {info['name']} ({info['role']})")

    # Get role (no nesting)
    def get_role(self, emp_id):
        if emp_id in self.employees:
            return self.employees[emp_id]["role"]
        else:
            return "Not Found"

    # Merge another department
    def merge_department(self, new_department):
        self.employees.update(new_department)

    # Total count
    def total_count(self):
        return len(self.employees)

    # Decision check
    def check_employee(self, target_id):
        if target_id in self.employees:
            print("Employee Ready")
        else:
            print("ID Missing")


# =========================
# Demonstration
# =========================

directory = EmployeeDirectory()

# Print total count
print("Total Employees:", directory.total_count())

# Update role of ID 102
directory.update_role(102, "Senior Analyst")

# Add new employee 104
directory.add_or_update_employee(104, "David Brown", "Intern")

print("\nUpdated Directory:")
directory.list_employees()

# Role lookup
print("\nRole Lookup:")
print("ID 101:", directory.get_role(101))  # Found
print("ID 999:", directory.get_role(999))  # Not Found

# Merge another department
new_department = {
    201: {"name": "Eve Black", "role": "HR Manager"},
    202: {"name": "Frank Green", "role": "Accountant"}
}

directory.merge_department(new_department)

print("\nMerged Directory:")
directory.list_employees()

# Decision check
directory.check_employee(201)


---------------------------------------------------------------------------------------------------------------

class EmployeeDirectory:
    def __init__(self):
        # Base directory with three employees
        self.employees = {
            101: {"name": "Alice Johnson", "role": "Manager"},
            102: {"name": "Bob Smith", "role": "Analyst"},
            103: {"name": "Carol White", "role": "Developer"}
        }

    def add_or_update_employee(self):
        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Name: ")
        role = input("Enter Role: ")
        self.employees[emp_id] = {"name": name, "role": role}
        print("Employee added/updated successfully.")

    def update_role(self):
        emp_id = int(input("Enter Employee ID to update: "))
        if emp_id in self.employees:
            new_role = input("Enter New Role: ")
            self.employees[emp_id]["role"] = new_role
            print("Role updated successfully.")
        else:
            print("Employee not found.")

    def list_employees(self):
        print("\nEmployee Roster:")
        for emp_id, info in self.employees.items():
            print(f"{emp_id} - {info['name']} ({info['role']})")

    def get_role(self):
        emp_id = int(input("Enter Employee ID to look up: "))
        if emp_id in self.employees:
            print("Role:", self.employees[emp_id]["role"])
        else:
            print("Not Found")

    def merge_department(self):
        print("Enter new department employees.")
        count = int(input("How many employees to merge? "))
        new_department = {}

        for _ in range(count):
            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter Name: ")
            role = input("Enter Role: ")
            new_department[emp_id] = {"name": name, "role": role}

        self.employees.update(new_department)
        print("Department merged successfully.")

    def total_count(self):
        print("Total Employees:", len(self.employees))

    def decision_check(self):
        target_id = int(input("Enter ID to check: "))
        if target_id in self.employees:
            print("Employee Ready")
        else:
            print("ID Missing")


# =========================
# Interactive Menu
# =========================

directory = EmployeeDirectory()

while True:
    print("\n===== Employee Directory Menu =====")
    print("1. Add/Update Employee")
    print("2. Update Role")
    print("3. List Employees")
    print("4. Get Role by ID")
    print("5. Merge Department")
    print("6. Total Employee Count")
    print("7. Decision Check")
    print("8. Exit")

    choice = input("Choose an option (1-8): ")

    if choice == "1":
        directory.add_or_update_employee()
    elif choice == "2":
        directory.update_role()
    elif choice == "3":
        directory.list_employees()
    elif choice == "4":
        directory.get_role()
    elif choice == "5":
        directory.merge_department()
    elif choice == "6":
        directory.total_count()
    elif choice == "7":
        directory.decision_check()
    elif choice == "8":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Please try again.")


