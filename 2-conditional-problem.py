from datetime import date

age = int(input("Enter your age: "))
day = date.today().strftime("%A")
price = 12 if age > 20 else 8

if day == "Wednesday":
    price = price - 2

print(f"Today is {day}. Your ticket costs ${price}.")