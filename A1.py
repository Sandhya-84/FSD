
name = input("Enter your name: ")
age = int(input("Enter your age: "))
branch = input("Enter your branch/major: ")
city = input("Enter your city: ")
goal = input("Enter your career goal: ")

print("\n" + "=" * 40)
print(f"{'ABOUT ME CARD':^40}")
print("=" * 40)
print(f"Name   : {name}")
print(f"Age    : {age}")
print(f"Branch : {branch}")
print(f"City   : {city}")
print(f"Goal   : {goal}")
print("=" * 40)

print("\n--- Quick Converter ---")
km = float(input("Enter distance in Kilometers: "))
usd = float(input("Enter amount in USD ($): "))
celsius = float(input("Enter temperature in Celsius: "))

miles = km * 0.621371
inr = usd * 84.50  
fahrenheit = (celsius * 9 / 5) + 32

print("\n--- Converted Values ---")
print(f"{km} km = {miles:.2f} miles")
print(f"${usd:.2f} USD = ₹{inr:.2f} INR")
print(f"{celsius}°C = {fahrenheit:.2f}°F")