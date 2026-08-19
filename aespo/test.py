id = input("Enter Employee ID: ")
name = input("Enter Employee Name: ")
birthday = input("Enter Employee Birthday (MM/DD/YYYY): ")
hours = float(input("Enter Hours Worked: "))
rate = float(input("Enter Hourly Rate: "))

print()
print("==========PAYSLIP==========")
print()

print("Employee ID  :", id)
print("Employee Name    :", name)
print("Birthday :", birthday)
print("Hours Worked :", hours)
print("Hourly Rate :", rate)
print("Gross Salary :", hours * rate)

print()
print("===========================")