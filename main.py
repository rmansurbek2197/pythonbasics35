class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.rented = False

    def rent(self):
        if not self.rented:
            self.rented = True
            return "Car rented successfully"
        else:
            return "Car is already rented"

    def return_car(self):
        if self.rented:
            self.rented = False
            return "Car returned successfully"
        else:
            return "Car is not rented"


class Customer:
    def __init__(self, name, surname, age):
        self.name = name
        self.surname = surname
        self.age = age
        self.rented_car = None

    def rent_car(self, car):
        if car.rented:
            return "Car is already rented"
        else:
            car.rent()
            self.rented_car = car
            return "Car rented successfully"

    def return_rented_car(self):
        if self.rented_car:
            self.rented_car.return_car()
            self.rented_car = None
            return "Car returned successfully"
        else:
            return "You did not rent any car"


class Rental:
    def __init__(self):
        self.cars = []
        self.customers = []

    def add_car(self, car):
        self.cars.append(car)

    def add_customer(self, customer):
        self.customers.append(customer)

    def rent_car(self, customer, car):
        return customer.rent_car(car)

    def return_rented_car(self, customer):
        return customer.return_rented_car()


class Payment:
    def __init__(self, amount):
        self.amount = amount

    def pay(self):
        return f"Paid {self.amount}"


class CarRentalSystem:
    def __init__(self):
        self.rental = Rental()

    def run(self):
        while True:
            print("1. Add car")
            print("2. Add customer")
            print("3. Rent car")
            print("4. Return car")
            print("5. Pay")
            print("6. Exit")
            choice = input("Choose an option: ")
            if choice == "1":
                brand = input("Enter car brand: ")
                model = input("Enter car model: ")
                year = int(input("Enter car year: "))
                car = Car(brand, model, year)
                self.rental.add_car(car)
            elif choice == "2":
                name = input("Enter customer name: ")
                surname = input("Enter customer surname: ")
                age = int(input("Enter customer age: "))
                customer = Customer(name, surname, age)
                self.rental.add_customer(customer)
            elif choice == "3":
                for i, car in enumerate(self.rental.cars):
                    print(f"{i+1}. {car.brand} {car.model} {car.year}")
                car_choice = int(input("Choose a car: ")) - 1
                for i, customer in enumerate(self.rental.customers):
                    print(f"{i+1}. {customer.name} {customer.surname}")
                customer_choice = int(input("Choose a customer: ")) - 1
                print(self.rental.rent_car(self.rental.customers[customer_choice], self.rental.cars[car_choice]))
            elif choice == "4":
                for i, customer in enumerate(self.rental.customers):
                    print(f"{i+1}. {customer.name} {customer.surname}")
                customer_choice = int(input("Choose a customer: ")) - 1
                print(self.rental.return_rented_car(self.rental.customers[customer_choice]))
            elif choice == "5":
                amount = float(input("Enter amount to pay: "))
                payment = Payment(amount)
                print(payment.pay())
            elif choice == "6":
                break
            else:
                print("Invalid choice")


if __name__ == "__main__":
    system = CarRentalSystem()
    system.run()