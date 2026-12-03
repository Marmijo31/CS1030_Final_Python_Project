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
    #inf is used to represent infinity, so the upper limit for "Obese" is set to infinity
    "Obese": (30, float("inf"))
}

def get_client_info():
    print("Hello, welcome to the BMI Calculator. Please input client's name, height (inches), weight (pounds), and age.")
    names.append(input("Name: "))
    heights.append(float(input("Height (inches): ")))
    weights.append(float(input("Weight (pounds): ")))
    ages.append(int(input("Age: ")))

get_client_info()

def calculate_bmi(weight, height):
    bmi = (weight / (height ** 2)) * 703
    #rounds the bmi to 2 decimal places
    return round(bmi, 2)

#this function takes in a BMI value and returns the corresponding category based on the reference ranges defined in the reference_bmi dictionary. It uses if-elif statements to check which range the BMI falls into and returns the appropriate category as a string.
def get_category(bmi):
    for bmi in bmi_categories:
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Healthy"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"

#range is used to loop through the length of the names list, which is the same as the length of the weights and heights lists. This allows us to calculate the BMI for each client and store the results in the bmi_results list. We also get the category for each BMI and store it in the bmi_categories list. 
for i in range(len(names)):
    bmi = calculate_bmi(weights[i], heights[i])
    bmi_results.append(bmi)
    category = get_category(bmi)
    bmi_categories.append(category)

    print(f"\n{names[i]}, your BMI is {bmi_results[i]}. You are categorized as: {bmi_categories[i]}.")
    print("")
    print("Reference ranges:")
    print("Underweight: below 18.5")
    print("Healthy: 18.5-24.9")
    print("Overweight: 25-29.9")
    print("Obese: 30 and above")