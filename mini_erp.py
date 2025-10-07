def manage_products():
    # global products
    f = open("inventory.txt", "r")
    data = f.read()
    f.close()
    products = eval(data)
    less_products = {}

    for product in products:
        if products[product]["stock"] <= 5:
            less_products[product] = products[product]["stock"]
        else:
            if product in less_products:
                less_products.pop(product)
    f = open("less_products.txt", "w")
    f.write(str(less_products))
    f.close()
    print("Written products which is less then 5")
    while True:
        print("""Mahsulotlarni boshqarish
    1. Joriy mahsulotlar
    2. Mahsulot qo'shish
    3. Ombordagi mahsulotlarni yangilash
    0.Back""")

        # for product in products:
        #     print(product)
        #     if int(products[product]["stock"]) < 5:
        #         less_products[product] = product["stock"]
        #         print(less_products)
        #         print(product["stock"])
        # f = open("less_products.txt", "w")
        # f.write(str(less_products))
        # f.close()
        choise = int(input("Choose a submenu: "))
        if choise == 1:
            print(f"Product:\n{products}")
        elif choise == 2:
            print("Add Product")
            param1 = input("Product Name: ").capitalize()
            param2 = int(input("Product Price: "))
            param3 = int(input("Product Quantity: "))
            products[param1] = { "stock": param3, "price":param2}
            f = open("inventory.txt", "w")
            f.write(str(products))
            f.close()
            print("Done")

        elif choise == 3:
            print("Update Products")
            print(products)
            param1 = input("Enter Product Name: ").capitalize()
            param2 = int(input("Enter Product Price: "))
            param3 = int(input("Enter Product Quantity: "))
            products[param1] = {"stock": param3, "price":param2}
            f = open("inventory.txt", "w")
            f.write(str(products))
            f.close()
            print("Done")
        elif choise == 0:
            mini_erp()
        else:
            manage_products()
# manage_products()

def manage_sales():
    f = open("sales.txt", "r")
    data = f.read()
    f.close()
    sales = eval(data)
    f = open("inventory.txt", "r")
    data = f.read()
    f.close()
    products = eval(data)
    while True:
        print("""Product Sales
            1. Buy
            2. Total sales
            0.Back""")
        choise = int(input("Choose a submenu: "))
        if choise == 1:
            print("Buy Something")
            print(products)
            param1 = input("Enter Product Name: ").capitalize()
            if param1 in products.keys():
                param2 = int(input("Enter Product Quantity: "))
                try:
                    if products[param1]["stock"] > param2:
                        new_stock = int(products[param1]["stock"]) - param2
                        products[param1]["stock"] = new_stock
                        f = open("inventory.txt", "w")
                        f.write(str(products))
                        f.close()
                    else:
                        raise Exception("Not enough stock")
                    if param1 in sales.keys():
                        sales[param1] = { "stock":(sales[param1]["stock"] + param2), "total_price": int(products[param1]["price"]) * int((sales[param1]["stock"] + param2))}
                        s = open("sales.txt", "w")
                        s.write(str(sales))
                        s.close()
                    else:
                        sales[param1] = {"stock":param2,
                                         "total_price": int(products[param1]["price"]) * int(param2)}
                        s = open("sales.txt", "w")
                        s.write(str(sales))
                        s.close()
                    print("Done")
                except:
                    print("Not enough stock")
            else:
                print("Sorry.The product does not exist.")
        elif choise == 2:
                print("Total sales")
                print(sales)
        elif choise == 0:
            mini_erp()
        else:
            manage_sales()

# manage_sales()

def manage_employees():
    f = open("employees.txt", "r")
    data = f.read()
    f.close()
    employees = eval(data)
    salarys = []
    while True:
        print("""Manage Employees
        1.Add Member
        2.Increase salary by percantage
        3.Max salary employees
        4.High salary from avg
        5.All employees
        0.Back""")
        choise = int(input("Choose a submenu: "))
        if choise == 1:
            param1 = input("Enter Employee Name: ").capitalize()
            employees[param1] = 100
            f = open("employees.txt", "w")
            f.write(str(employees))
            f.close()
        elif choise == 2:
            print(employees)
            param1 = input("Enter Employee Name: ").capitalize()
            param2 = int(input("Enter Salary percentage: "))
            new_salary = employees[param1] + (employees[param1] * (param2/100))
            employees[param1] = new_salary
            f = open("employees.txt", "w")
            f.write(str(employees))
            f.close()
        elif choise == 3:
            # with list comprehantion
            max_salary = max(employees.values())
            n = [(name , salary) for name, salary in employees.items() if salary == max_salary]
            print(f"High salary employee - {n}")

            # without list comprehantion
            # for employ in employees:
            #     for sal in employees.values():
            #         salarys.append(int(sal))
            #     if employees[employ] == max(salarys):
            #         print(f"High salary employee - {employ}: {employees[employ]}")
        elif choise == 4:
            # with list comprehantion
            avg_salary = sum(employees.values()) / len(employees)
            n = [(name, salary) for name, salary in employees.items() if salary > avg_salary]
            print(f"High from avg salary employees - {n}")

            # without list comprehantion

            # for employ in employees:
            #     for sal in employees.values():
            #         salarys.append(int(sal))
            #     if employees[employ] > (sum(salarys)/len(salarys)):
            #         print(f"High from avg salary employees - {employ}: {employees[employ]}")

        elif choise == 5:
            print(employees)
        elif choise == 0:
            mini_erp()
        else:
            manage_employees()

# manage_employees()

def reports():
    f1 = open("inventory.txt", "r")
    data1 = f1.read()
    f1.close()
    products = eval(data1)
    f2 = open("employees.txt", "r")
    data2 = f2.read()
    f2.close()
    workers = eval(data2)
    f3 = open("sales.txt", "r")
    data3 = f3.read()
    f3.close()
    sales = eval(data3)
    f4 = open("less_products.txt", "r")
    data4 = f4.read()
    f4.close()
    less_products = eval(data4)
    f5 = open("reports.txt", "r")
    data5 = f5.read()
    f5.close()
    reports = eval(data5)
    while True:
        print("""Analysis
        1.Total sales
        2.Best-selling products
        3.Lowest stock products
        4.Ascending amount of products
        0.Back
        """)

        choise = int(input("Choose a submenu: "))
        if choise == 1:
            total_amount = 0
            for product in sales:
                total_amount += int(sales[product]["total_price"])
            print(f"Total amount:{total_amount}")
            wr = {"Report1": f"Total amount:{total_amount}"}
            reports.update(wr)
            wrf = open("reports.txt", "w")
            wrf.write(str(reports))
            wrf.close()
        elif choise == 2:
            counts_products = []
            for product in sales:
                counts_products.append((product, int(sales[product]["stock"])))
            dd = [(stock, name) for name, stock in counts_products]
            dd.sort(reverse=True)
            sorted = [(name, stock) for stock, name in dd]
            print(f"Best-sales product: {sorted[0]}")
            wr = {"Report2" : f"Best-sales product: {sorted[0]}"}
            reports.update(wr)
            wrf = open("reports.txt", "w")
            wrf.write(str(reports))
            wrf.close()
        elif choise == 3:
            counts_products = []
            for product in less_products:
                counts_products.append((product, less_products[product]))
            dd = [(stock, name) for name, stock in counts_products]
            dd.sort()
            sorted = [(name, stock) for stock, name in dd]
            print(f"Lowest stock product: {sorted[0]}")
            wr = {"Report3" : f"Lowest stock product: {sorted[0]}"}
            reports.update(wr)
            wrf = open("reports.txt", "w")
            wrf.write(str(reports))
            wrf.close()
        elif choise == 4:
            counts_products = []
            for product in sales:
                counts_products.append((product, int(sales[product]["total_price"])))
            dd = [(stock, name) for name, stock in counts_products]
            dd.sort(reverse=True)
            sorted = [(name, stock) for stock, name in dd]
            print(f"Best-sales product: {sorted}")

            wr = {"Report4" : f"Best-sales product: {sorted}"}
            reports.update(wr)
            wrf = open("reports.txt", "w")
            wrf.write(str(reports))
            wrf.close()
        elif choise == 0:
            mini_erp()
        else:
            reports()

# reports()

def mini_erp():
    while True:
        print("""---Mini ERP system--
    1. Mahsulotlarni boshqarish
    2. Savdoni qayd etish
    3. Xodimlarni boshqarish
    4. Hisobotlar
    5. Chiqish""")
        choise = int(input("Choose a menu: "))
        if choise == 1:
            manage_products()
        elif choise == 2:
            manage_sales()
        elif choise == 3:
            manage_employees()
        elif choise == 4:
            reports()
        elif choise == 5:
            break
        exit()


mini_erp()
























