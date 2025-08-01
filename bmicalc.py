def calculate_bmi(weight,height):
    bmi=weight/(height**2)
    return bmi

def get_bmi_category(bmi):
    if bmi<18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obesity"
        
def main():
    print("Welcome to BMI calculator")

    weight = float(input("Enter your weight in kilograms:"))
    height = float(input("Enter your height in meters:"))

    if weight <=0 or height<=0:
        print("Weight and height must be positive")
        return
    
    bmi = calculate_bmi(weight,height)
    category = get_bmi_category(bmi)
    
    print(f"your bmi is {bmi:.2f}")
    print(f"BMI category: {category}")

if __name__=="__main__":
    main()