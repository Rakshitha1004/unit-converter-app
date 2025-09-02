def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles / 0.621371

def c_to_f(celsius):
    return (celsius * 9/5) + 32

def f_to_c(fahrenheit):
    return (fahrenheit - 32) * 5/9

def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(pounds):
    return pounds / 2.20462

def cm_to_inches(cm):
    return cm / 2.54

def inches_to_cm(inches):
    return inches * 2.54

def liters_to_gallons(liters):
    return liters * 0.264172

def gallons_to_liters(gallons):
    return gallons / 0.264172

def sqm_to_sqft(sqm):
    return sqm * 10.7639

def sqft_to_sqm(sqft):
    return sqft / 10.7639


while True:
    print("\n🌍 Unit Converter")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Kilograms to Pounds")
    print("6. Pounds to Kilograms")
    print("7. Centimeters to Inches")
    print("8. Inches to Centimeters")
    print("9. Liters to Gallons")
    print("10. Gallons to Liters")
    print("11. Square meters to Square feet")
    print("12. Square feet to Square meters")
    print("0. Exit")

    choice = input("Choose conversion (0-12): ")

    try:
        if choice == '1':
            km = float(input("Enter kilometers: "))
            print(f"{km} km = {km_to_miles(km):.2f} miles")
        elif choice == '2':
            miles = float(input("Enter miles: "))
            print(f"{miles} miles = {miles_to_km(miles):.2f} km")
        elif choice == '3':
            c = float(input("Enter Celsius: "))
            print(f"{c}°C = {c_to_f(c):.2f}°F")
        elif choice == '4':
            f = float(input("Enter Fahrenheit: "))
            print(f"{f}°F = {f_to_c(f):.2f}°C")
        elif choice == '5':
            kg = float(input("Enter kilograms: "))
            print(f"{kg} kg = {kg_to_pounds(kg):.2f} pounds")
        elif choice == '6':
            pounds = float(input("Enter pounds: "))
            print(f"{pounds} pounds = {pounds_to_kg(pounds):.2f} kg")
        elif choice == '7':
            cm = float(input("Enter centimeters: "))
            print(f"{cm} cm = {cm_to_inches(cm):.2f} inches")
        elif choice == '8':
            inches = float(input("Enter inches: "))
            print(f"{inches} inches = {inches_to_cm(inches):.2f} cm")
        elif choice == '9':
            liters = float(input("Enter liters: "))
            print(f"{liters} L = {liters_to_gallons(liters):.2f} gallons")
        elif choice == '10':
            gallons = float(input("Enter gallons: "))
            print(f"{gallons} gallons = {gallons_to_liters(gallons):.2f} L")
        elif choice == '11':
            sqm = float(input("Enter square meters: "))
            print(f"{sqm} m² = {sqm_to_sqft(sqm):.2f} ft²")
        elif choice == '12':
            sqft = float(input("Enter square feet: "))
            print(f"{sqft} ft² = {sqft_to_sqm(sqft):.2f} m²")
        elif choice == '0':
            print("👋 Exiting Unit Converter. Goodbye!")
            break
        else:
            print("❌ Invalid choice.")
    except ValueError:
        print("❌ Please enter a valid number.")
