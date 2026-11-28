
# Employee Payroll and Deduction Analysis

print("===== EMPLOYEE PAYROLL SYSTEM =====")

# Employee details
name = input("Enter employee name: ")
employee_id = input("Enter employee ID: ")

basic = float(input("Enter basic salary: "))
overtime_hours = float(input("Enter overtime hours: "))
incentive = float(input("Enter incentive amount: "))

# Calculate allowances
hra = basic * 0.20
da = basic * 0.10

# Calculate overtime payment
overtime = overtime_hours * 200

# Calculate gross salary
gross_salary = basic + hra + da + overtime + incentive

# Progressive deductions
if gross_salary <= 20000:
    deduction = gross_salary * 0.05

elif gross_salary <= 50000:
    deduction = (20000 * 0.05) + ((gross_salary - 20000) * 0.10)

else:
    deduction = (20000 * 0.05) + (30000 * 0.10) + ((gross_salary - 50000) * 0.15)

# Calculate net salary
net_salary = gross_salary - deduction

# Display salary statement
print("\n===== EMPLOYEE SALARY STATEMENT =====")

print("Employee Name:", name)
print("Employee ID:", employee_id)

print("\nBasic Salary: Rs.", basic)
print("HRA: Rs.", hra)
print("DA: Rs.", da)
print("Overtime Payment: Rs.", overtime)
print("Incentive: Rs.", incentive)

print("--------------------------------")

print("Gross Salary: Rs.", gross_salary)
print("Total Deduction: Rs.", deduction)
print("Net Salary: Rs.", net_salary)

print("--------------------------------")
print("Salary Calculation Completed")
