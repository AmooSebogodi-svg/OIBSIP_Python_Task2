name= input("Enter user name: ")
weight= float(input("Enter user weight (kg): "))
height= float(input("Enter user height (m): "))

if weight <= 0 or height <= 0:
    print("Error: weight and height must be greater than 0, please try again.")
else:
    bmi= weight/(height**2)
    print(f"{name}, your BMI is: {bmi:.2f}")
    if bmi < 18.5:
        print(f"{name} your BMI falls within the underweight range.")
    elif 18.5 <= bmi < 25:
        print(f"{name} your BMI falls within the normal weight range.")
    elif 25 <= bmi < 30:
        print(f"{name} your BMI falls within the overweight range.")
    else:
        print(f"{name} your BMI falls within the obesity range.")



