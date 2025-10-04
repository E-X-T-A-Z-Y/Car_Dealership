from datetime import datetime, date

class Employees:
    _next_id = 1
    def __init__(self, full_name, position, phone, email):
        self.id = Employees._next_id
        Employees._next_id += 1
        self.full_name = full_name
        self.position = position
        self.phone = phone
        self.email = email
    def __str__(self):
        return f"[{self.id}]{self.full_name} --- {self.position}\n Телефон: {self.phone}\n Емейл: {self.email}"

class Car:
    _next_id = 1
    def __init__(self, name, model, year, cost, sale_price):
        self.id = Car._next_id
        Car._next_id += 1
        self.name = name
        self.model = model
        self.year = int(year)
        self.cost = float(cost)
        self.sale_price = float(sale_price)
    def __str__(self):
        return (f"[{self.id}] Виробник: {self.name} Модель: {self.model} Рік випуску: {self.year}\n"
                f"Собівартість: {self.cost}$ Ціна продажу: {self.sale_price}$")

class Sale:
    _next_id = 1
    def __init__(self, employee_id, car_id, sold_date, real_price):
        self.id = Sale._next_id
        Sale._next_id += 1
        self.employee_id = int(employee_id)
        self.car_id = int(car_id)
        if isinstance(sold_date, date):
            self.sold_date = sold_date
        else:
            self.sold_date = datetime.strptime(sold_date, "%Y-%m-%d").date()
        self.real_price = float(real_price)
    def __str__(self):
        return f"[{self.id}] {self.sold_date} | EmpID: {self.employee_id} | CarID: {self.car_id} | Ціна: {self.real_price}$"


employees = [
    Employees("Іван Петренко","Менеджер","0501112233","ivan.petrenko@example.com"),
    Employees("Марія Коваль","Продавець","0672345678","maria.koval@example.com"),
    Employees("Олег Бондар","Старший продавець","0937771122","oleg.bondar@example.com"),
    Employees("Олена Мельник","Консультант","0971122334","olena.melnyk@example.com"),
    Employees("Сергій Ткаченко","Менеджер","0639988776","serhii.tk@example.com"),
    Employees("Наталя Антонюк","Продавець","0954455667","n.anton@example.com"),
    Employees("Анна Юрченко","Маркетолог","0992233445","anna.yur@example.com"),
    Employees("Юрій Іванов","Продавець","0685566778","yurii.ivanov@example.com"),
    Employees("Ірина Лисенко","Продавець","0733344556","iryna.lysenko@example.com"),
    Employees("Віктор Романюк","Менеджер","0502223344","v.romanyuk@example.com"),
    Employees("Андрій Козак","Продавець","0679988122","andrii.kozak@example.com"),
    Employees("Богдан Чумак","Консультант","0935566001","bohdan.chumak@example.com"),
    Employees("Тарас Кравчук","Продавець","0507700332","taras.krav@example.com"),
    Employees("Світлана Савченко","Маркетолог","0974411223","svit.savchenko@example.com"),
    Employees("Микола Діденко","Продавець","0638877665","mykola.didenko@example.com"),
    Employees("Руслан Войтенко","Продавець","0957788990","ruslan.voy@example.com"),
    Employees("Катерина Клименко","Консультант","0991100223","katia.klim@example.com"),
    Employees("Дмитро Марченко","Продавець","0683322110","d.marchenko@example.com"),
    Employees("Леся Ганна","Продавець","0732211334","lesia.hanna@example.com"),
    Employees("Володимир Соловей","Менеджер","0504455667","volodymyr.solovey@example.com"),
]

cars = [
    Car("Audi","A4",2019,16000,20500), Car("Audi","A6",2020,22000,27500), Car("Audi","Q5",2018,21000,26000),
    Car("BMW","320",2019,18000,23000), Car("BMW","520",2021,26000,32000), Car("BMW","X3",2017,20000,25500),
    Car("Toyota","Corolla",2020,14000,18500), Car("Toyota","Camry",2021,21000,26500), Car("Toyota","RAV4",2019,20000,25500),
    Car("Volkswagen","Golf",2018,13000,17000), Car("Volkswagen","Passat",2020,17000,22000), Car("Volkswagen","Tiguan",2021,22000,27500),
    Car("Mercedes","C200",2019,24000,30000), Car("Mercedes","GLC",2018,26000,32000), Car("Mercedes","E200",2021,28000,34500),
    Car("Hyundai","Elantra",2019,12000,15500), Car("Hyundai","Tucson",2020,18000,22500), Car("Hyundai","Sonata",2018,14000,18000),
    Car("Kia","Ceed",2019,11500,15000), Car("Kia","Sportage",2020,17000,21500), Car("Kia","Sorento",2018,21000,26000),
    Car("Skoda","Octavia",2019,13000,17000), Car("Skoda","Superb",2020,19000,24000), Car("Skoda","Kodiaq",2021,24000,30000),
    Car("Nissan","Qashqai",2019,15000,19500), Car("Nissan","X-Trail",2020,19000,24000), Car("Nissan","Juke",2018,11000,14500),
    Car("Ford","Focus",2018,11000,14500), Car("Ford","Mondeo",2019,16000,20500), Car("Ford","Kuga",2021,20000,25000),
    Car("Audi","A3",2018,12000,15500), Car("Audi","Q7",2020,30000,37000), Car("BMW","X5",2019,32000,39500),
    Car("Toyota","Yaris",2018,9000,12000), Car("Toyota","C-HR",2021,18000,23000),
    Car("Volkswagen","Polo",2019,10000,13500), Car("Volkswagen","Jetta",2018,11000,14500),
    Car("Mercedes","GLE",2020,36000,44000), Car("Mercedes","GLA",2019,26000,32000),
    Car("Hyundai","Kona",2021,16000,20500), Car("Hyundai","i30",2018,10000,13500),
    Car("Kia","Rio",2019,9000,12000), Car("Kia","Sorento",2021,23000,28500),
    Car("Skoda","Karoq",2019,16000,20500), Car("Skoda","Octavia",2021,15000,19500),
    Car("Nissan","Micra",2018,8000,10500), Car("Nissan","Qashqai",2021,17000,21500),
    Car("Ford","Fiesta",2018,8500,11000), Car("Ford","Kuga",2020,19000,24000),
]

sales = [
    Sale(1,1,date(2021,1,15),20000), Sale(2,2,date(2021,3,20),27000), Sale(3,3,date(2021,5,10),25000), Sale(4,4,date(2021,7,25),22500), Sale(5,5,date(2021,9,12),31000),
    Sale(6,6,date(2021,11,30),24500), Sale(7,7,date(2022,2,14),18000), Sale(8,8,date(2022,4,18),26000), Sale(9,9,date(2022,6,5),24000), Sale(10,10,date(2022,8,29),16500),
    Sale(11,11,date(2022,10,17),23000), Sale(12,12,date(2022,12,22),25500), Sale(13,13,date(2023,1,19),29000), Sale(14,14,date(2023,3,27),18500), Sale(15,15,date(2023,5,14),32000),
    Sale(16,16,date(2023,7,2),15000), Sale(17,17,date(2023,9,21),20000), Sale(18,18,date(2023,11,11),17500), Sale(19,19,date(2024,2,5),14500), Sale(20,20,date(2024,4,9),30500),
    Sale(1,21,date(2024,6,23),27000), Sale(2,22,date(2024,8,15),23500), Sale(3,23,date(2024,10,28),29500), Sale(4,24,date(2024,12,19),16000), Sale(5,25,date(2025,1,8),19000),
    Sale(6,26,date(2025,3,3),22000), Sale(7,27,date(2025,4,21),14000), Sale(8,28,date(2025,6,10),20000), Sale(9,29,date(2025,8,5),15500), Sale(10,30,date(2025,9,18),25000),
    Sale(11,31,date(2021,2,10),15000), Sale(12,32,date(2021,4,12),35000), Sale(13,33,date(2021,6,25),38000), Sale(14,34,date(2021,8,19),11500), Sale(15,35,date(2021,10,30),21000),
    Sale(16,36,date(2021,12,15),12000), Sale(17,37,date(2022,1,28),15000), Sale(18,38,date(2022,3,14),43000), Sale(19,39,date(2022,5,9),30000), Sale(20,40,date(2022,7,20),19500),
    Sale(1,41,date(2022,9,2),13500), Sale(2,42,date(2022,11,8),26000), Sale(3,43,date(2023,1,16),10000), Sale(4,44,date(2023,3,11),27000), Sale(5,45,date(2023,5,22),31000),
    Sale(6,46,date(2023,7,18),19000), Sale(7,47,date(2023,9,29),9500), Sale(8,48,date(2023,11,30),18000), Sale(9,49,date(2024,1,22),10500), Sale(10,50,date(2024,3,15),23000),
    Sale(11,1,date(2024,5,9),20000), Sale(12,2,date(2024,7,14),27500), Sale(13,3,date(2024,9,28),24000), Sale(14,4,date(2024,11,17),21000), Sale(15,5,date(2025,1,19),32500),
    Sale(16,6,date(2025,3,11),24500), Sale(17,7,date(2025,5,5),17500), Sale(18,8,date(2025,6,30),27000), Sale(19,9,date(2025,8,20),25000), Sale(20,10,date(2025,9,12),16000),
    Sale(1,11,date(2021,2,15),21000), Sale(2,12,date(2021,4,25),24000), Sale(3,13,date(2021,6,17),31000), Sale(4,14,date(2021,8,29),20000), Sale(5,15,date(2021,10,9),33000),
    Sale(6,16,date(2021,12,11),16000), Sale(7,17,date(2022,1,20),19000), Sale(8,18,date(2022,3,15),18000), Sale(9,19,date(2022,5,27),15000), Sale(10,20,date(2022,7,16),29500),
    Sale(11,21,date(2022,9,25),26000), Sale(12,22,date(2022,11,6),25000), Sale(13,23,date(2023,1,18),30000), Sale(14,24,date(2023,3,10),15000), Sale(15,25,date(2023,5,2),18500),
    Sale(16,26,date(2023,7,19),22000), Sale(17,27,date(2023,9,1),12000), Sale(18,28,date(2023,11,12),20500), Sale(19,29,date(2024,1,3),16000), Sale(20,30,date(2024,3,25),24500),
    Sale(1,31,date(2024,5,7),15000), Sale(2,32,date(2024,7,29),36000), Sale(3,33,date(2024,9,13),40000), Sale(4,34,date(2024,11,4),12000), Sale(5,35,date(2025,1,27),22000),
    Sale(6,36,date(2025,3,15),13000), Sale(7,37,date(2025,5,28),15500), Sale(8,38,date(2025,7,22),45000), Sale(9,39,date(2025,9,10),31000), Sale(10,40,date(2025,9,30),20000),
]


def add_employee():
    full_name = input("ПІБ: ")
    position  = input("Посада: ")
    phone     = input("Телефон: ")
    email     = input("Email: ")
    emp = Employees(full_name, position, phone, email)
    employees.append(emp)
    print(f"Додано: {emp}")

def list_employee():
    if not employees:
        print("Немає співробітників!")
        return
    for e in employees:
        print(f"{e}\n")

def add_car():
    name  = input("Виробник: ")
    model = input("Модель: ")
    year  = int(input("Рік: "))
    cost  = float(input("Собівартість: "))
    price = float(input("Потенційна ціна: "))
    car = Car(name, model, year, cost, price)
    cars.append(car)
    print(f"Додано: {car}")

def list_cars():
    if not cars:
        print("Немає машин!")
        return
    for c in cars:
        print(f"{c}\n")

def add_sale():
    if not employees or not cars:
        print("Немає співробітників або авто для продажу!")
        return
    emp_id     = int(input("ID Співробітника: "))
    car_id     = int(input("ID Автомобіля: "))
    date_str   = input("Дата (РРРР-ММ-ДД): ")
    real_price = float(input("Реальна ціна продажу: "))
    sale = Sale(emp_id, car_id, date_str, real_price)
    sales.append(sale)
    print(f"Додано: {sale}")

def list_sales():
    if not sales:
        print("Немає продажів!")
        return
    for s in sales:
        emp = next((e for e in employees if e.id == s.employee_id), None)
        car = next((c for c in cars if c.id == s.car_id), None)
        profit = s.real_price - (car.cost if car else 0.0)
        print(f"{s}\n Співробітник: {emp.full_name if emp else '?'}\n Авто: {car.name if car else '?'} {car.model if car else ''}\n Прибуток: {profit}$\n")


def input_date(prompt):
    while True:
        s = input(f"{prompt} (РРРР-ММ-ДД): ").strip()
        try:
            return datetime.strptime(s, "%Y-%m-%d").date()
        except ValueError:
            print("✖ Некоректна дата. Приклад: 2024-07-15")

def best_selling_car_in_period():
    d1 = input_date("Початкова дата")
    d2 = input_date("Кінцева дата")
    if d2 < d1: d1, d2 = d2, d1
    counts = {}
    for s in sales:
        if d1 <= s.sold_date <= d2:
            car = next((c for c in cars if c.id == s.car_id), None)
            if car:
                key = f"{car.name} {car.model}"
                counts[key] = counts.get(key, 0) + 1
    if not counts:
        print(f"Немає продажів у період {d1} — {d2}."); return
    best_name, best_cnt = None, -1
    for k, v in counts.items():
        if v > best_cnt:
            best_name, best_cnt = k, v
    print(f"Найбільш продаваний автомобіль за період {d1} — {d2}: {best_name} (продажів: {best_cnt})")

def best_salesperson_in_period():
    d1 = input_date("Початкова дата")
    d2 = input_date("Кінцева дата")
    if d2 < d1: d1, d2 = d2, d1
    totals = {}
    for s in sales:
        if d1 <= s.sold_date <= d2:
            car = next((c for c in cars if c.id == s.car_id), None)
            cost = car.cost if car else 0.0
            totals[s.employee_id] = totals.get(s.employee_id, 0.0) + (s.real_price - cost)
    if not totals:
        print(f"Немає продажів у період {d1} — {d2}."); return
    best_emp_id, best_total = None, None
    for emp_id, total in totals.items():
        if best_total is None or total > best_total:
            best_emp_id, best_total = emp_id, total
    emp = next((e for e in employees if e.id == best_emp_id), None)
    name = emp.full_name if emp else f"Emp#{best_emp_id}"
    print(f"Найуспішніший торговець за період {d1} — {d2}:\n{name}\nСумарний прибуток: {best_total:.2f}$")

def total_profit_in_period():
    d1 = input_date("Початкова дата")
    d2 = input_date("Кінцева дата")
    if d2 < d1: d1, d2 = d2, d1
    total = 0.0
    for s in sales:
        if d1 <= s.sold_date <= d2:
            car = next((c for c in cars if c.id == s.car_id), None)
            cost = car.cost if car else 0.0
            total += (s.real_price - cost)
    print(f"Сумарний прибуток за період {d1} — {d2}: {total:.2f}$")


def menu():
    while True:
        print("""
=== Автосалон ===
1. Додати співробітника
2. Показати співробітників
3. Додати авто
4. Показати авто
5. Додати продаж
6. Показати продажі
7. Найбільш продаваний авто за період
8. Найуспішніший торговець за період
9. Сумарний прибуток за період
0. Вихід
""")
        choice = input("Вибір: ").strip()
        if   choice == "1": add_employee()
        elif choice == "2": list_employee()
        elif choice == "3": add_car()
        elif choice == "4": list_cars()
        elif choice == "5": add_sale()
        elif choice == "6": list_sales()
        elif choice == "7": best_selling_car_in_period()
        elif choice == "8": best_salesperson_in_period()
        elif choice == "9": total_profit_in_period()
        elif choice == "0": break
        else: print("Некоректний вибір!")

if __name__ == "__main__":
    menu()
