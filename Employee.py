import csv

print("------------------------------")
print("🏆Employee Management System🏆")
print("------------------------------")


def add_employee():
    try:
        fh = open("employee.csv", "a", newline='')
        csr = csv.writer(fh)

        eid = int(input("Enter employee id: "))
        ename = input("Enter employee name: ")
        dept = input("Enter employee dept: ")
        salary = float(input("Enter employee salary: "))

        csr.writerow([eid, ename, dept, salary])
        print("Record Added Successfully.")

    except Exception as e:
        print(e)

    fh.close()


def display_records():
    fp = open("employee.csv")
    csr = csv.reader(fp)

    for i in csr:
        print(i)

    fp.close()


def search_employee():
    eid = int(input("Enter employee id to search: "))

    fp = open("employee.csv", "r")
    csr = csv.reader(fp)

    found = False

    for row in csr:
        if int(row[0]) == eid:
            print("Employee Found")
            print("Employee ID:", row[0])
            print("Employee Name:", row[1])
            print("Department:", row[2])
            print("Salary:", row[3])
            found = True
            break

    if found == False:
        print("Employee Not Found")

    fp.close()


def max_salary():
    fp = open("employee.csv", "r")
    csr = csv.reader(fp)

    max_sal = 0
    employee = None

    for row in csr:
        salary = float(row[3])

        if salary > max_sal:
            max_sal = salary
            employee = row

    if employee:
        print("Employee with Maximum Salary")
        print("Employee ID:", employee[0])
        print("Employee Name:", employee[1])
        print("Department:", employee[2])
        print("Salary:", employee[3])
    else:
        print("No Records Found")

    fp.close()


def quit_system():
    print("Thank You! Visit Again.....")


while True:
    print("1.Add employee\n2.Show all records\n3.Search employee\n4.Max Salary\n5.Quit")
    choice = int(input("Enter your Choice: "))

    match choice:
        case 1:
            add_employee()

        case 2:
            display_records()

        case 3:
            search_employee()

        case 4:
            max_salary()

        case 5:
            quit_system()
            break
