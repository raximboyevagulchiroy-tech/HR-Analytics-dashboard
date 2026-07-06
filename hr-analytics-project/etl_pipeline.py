import sqlite3
import pandas as pd
import os

# 1. Papkalarni yaratish
os.makedirs('bronze', exist_ok=True)
os.makedirs('silver', exist_ok=True)
os.makedirs('gold', exist_ok=True)

# 2. SQLite bazaga ulanish (o'zingizning sample-database.db yo'lini yozing)
conn = sqlite3.connect(r'C:\Users\User\Downloads\Telegram Desktop\sample-database.db')

# 3. BRONZE — xom ma'lumotni o'qib, o'zgarishsiz saqlash
employees_raw = pd.read_sql("SELECT * FROM employees", conn)
departments_raw = pd.read_sql("SELECT * FROM departments", conn)

employees_raw.to_csv('bronze/employees_raw.csv', index=False)
departments_raw.to_csv('bronze/departments_raw.csv', index=False)

print("BRONZE tayyor!")
print(employees_raw.shape)
print(departments_raw.shape)

conn.close()

# 4. SILVER — tozalash bosqichi

# Employees ni tozalash
employees_clean = employees_raw.copy()
employees_clean = employees_clean.dropna(subset=['employee_id'])  # asosiy ID bo'lmasa - o'chirish
employees_clean = employees_clean.drop_duplicates(subset=['employee_id'])  # dublikatlarni olib tashlash
employees_clean['salary'] = pd.to_numeric(employees_clean['salary'], errors='coerce')  # son tipiga o'tkazish
employees_clean['salary'] = employees_clean['salary'].fillna(employees_clean['salary'].median())  # NULL larni median bilan to'ldirish

# Departments ni tozalash
departments_clean = departments_raw.copy()
departments_clean = departments_clean.dropna(subset=['department_id'])
departments_clean = departments_clean.drop_duplicates(subset=['department_id'])

# Natijani saqlash
employees_clean.to_csv('silver/employees_clean.csv', index=False)
departments_clean.to_csv('silver/departments_clean.csv', index=False)

print("SILVER tayyor!")
print(f"Employees: {employees_raw.shape[0]} -> {employees_clean.shape[0]} qator")
print(f"Departments: {departments_raw.shape[0]} -> {departments_clean.shape[0]} qator")

# 5. GOLD — Star Schema yaratish (Fact + Dimension)

# DIMENSION: dim_department (departament haqida tavsif)
dim_department = departments_clean[['department_id', 'department_name']].copy()
dim_department.to_csv('gold/dim_department.csv', index=False)

# DIMENSION: dim_employee (xodim haqida tavsif - lavozim, ism va h.k.)
dim_employee = employees_clean[['employee_id', 'first_name', 'last_name', 'job_id', 'hire_date']].copy()
dim_employee.to_csv('gold/dim_employee.csv', index=False)

# FACT: fact_employee_salary (o'lchanadigan son - maosh, departament va xodimga bog'langan)
fact_salary = employees_clean[['employee_id', 'department_id', 'salary']].copy()
fact_salary.to_csv('gold/fact_employee_salary.csv', index=False)

# Qo'shimcha: GOLD daражасида tayyor agregatsiya - har departament bo'yicha statistika
department_summary = employees_clean.groupby('department_id').agg(
    employee_count=('employee_id', 'count'),
    avg_salary=('salary', 'mean'),
    max_salary=('salary', 'max')
).reset_index()

department_summary = department_summary.merge(dim_department, on='department_id', how='left')
department_summary.to_csv('gold/department_summary.csv', index=False)

print("GOLD tayyor!")
print("\nYaratilgan fayllar:")
print("- dim_department.csv")
print("- dim_employee.csv")
print("- fact_employee_salary.csv")
print("- department_summary.csv")
print("\nDepartment Summary namunasi:")
print(department_summary.head())