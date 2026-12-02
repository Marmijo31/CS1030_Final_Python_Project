#This is my final python script for CS 1030. It is a simple BMI calculator for trainers to use to quickly claculate clients BMI to see where the client is at in terms of their health.

names = [] 
heights = []
weights = []
ages = []
bmi_results = []
bmi_categories = [] 

reference_bmi = {
    "Underweight": (0, 18.5),
    "Healthy": (18.5, 25),
    "Overweight": (25, 30),
    "Obese": (30, float("inf"))
}

def get_client_info():
    print("Hello, welcome to the BMI Calculator. Please input client's name, height (inches), weight (pounds), and age.")
    names.append(input("Name: "))
    heights.append(float(input("Height (inches): ")))
    weights.append(float(input("Weight (pounds): ")))
    ages.append(int(input("Age: ")))

get_client_info()