#this is my final python project for CS1030
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "saved info.txt")


def get_user_name(user_info):
    """Task 1: ask for the user's name and add it to the list."""
    name = input("Enter your name: ").strip().replace(",", "")
    user_info.append(name)
    return user_info


def get_user_measurements(age_list, height_list, weight_list):
    """Task 2: ask for age, height (inches), and weight (lbs) and store them."""
    age = int(input("Enter your age: "))
    height = float(input("Enter your height (inches): "))
    weight = float(input("Enter your weight (lbs): "))

    age_list.append(age)
    height_list.append(height)
    weight_list.append(weight)
    return age_list, height_list, weight_list


def calculate_bmi(weight_list, height_list):
    """Task 3: BMI = weight / (height * height) * 703, one entry per user."""
    bmi_list = []
    for i in range(len(weight_list)):
        bmi = weight_list[i] / (height_list[i] * height_list[i]) * 703
        bmi_list.append(round(bmi, 2))
    return bmi_list


def compare_bmi_with_reference(bmi_list, age_list):
    """Task 4: compare each BMI with the adult reference ranges."""
    category_list = []
    for bmi in bmi_list:
        if bmi < 18.5:
            category_list.append("Underweight")
        elif bmi < 25.0:
            category_list.append("Healthy")
        elif bmi < 30.0:
            category_list.append("Overweight")
        else:
            category_list.append("Obese")
    return category_list


def tell_user_result(name_list, bmi_list, category_list):
    """Task 5: build a result message for each user."""
    results = []
    for i in range(len(name_list)):
        message = (f"{name_list[i]}, your BMI is {bmi_list[i]:.2f}. "
                   f"Your category is {category_list[i]}.")
        results.append(message)
    return results


def load_data(name_list, age_list, height_list, weight_list):
    """Read saved users from the text file into the lists."""
    try:
        with open(DATA_FILE, "r") as f:
            for line in f:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(",")
                name_list.append(parts[0])
                age_list.append(int(parts[1]))
                height_list.append(float(parts[2]))
                weight_list.append(float(parts[3]))
    except FileNotFoundError:
        pass  # first run, no file yet


def save_all(name_list, age_list, height_list, weight_list):
    """Rewrite the whole file from the lists (used for new users and updates)."""
    with open(DATA_FILE, "w") as f:
        for i in range(len(name_list)):
            f.write(f"{name_list[i]},{age_list[i]},{height_list[i]},{weight_list[i]}\n")


def update_user(index, age_list, height_list, weight_list):
    """Ask for new measurements and replace the old ones at this index."""
    new_age, new_height, new_weight = [], [], []
    get_user_measurements(new_age, new_height, new_weight)
    age_list[index] = new_age[0]
    height_list[index] = new_height[0]
    weight_list[index] = new_weight[0]


def main():
    print("Welcome to the BMI Calculator!")
    name_list = []
    age_list = []
    height_list = []
    weight_list = []

    load_data(name_list, age_list, height_list, weight_list)

    name = input("Enter your name: ").strip().replace(",", "")

    # Look for a saved user (ignoring upper/lower case)
    index = None
    for i in range(len(name_list)):
        if name_list[i].lower() == name.lower():
            index = i
            break

    if index is None:
        # New user
        name_list.append(name)
        get_user_measurements(age_list, height_list, weight_list)
        index = len(name_list) - 1
        save_all(name_list, age_list, height_list, weight_list)
        print("Saved!")
    else:
        # Returning user
        print(f"Welcome back, {name_list[index]}! Here is your saved info.")
        print(f"Age: {age_list[index]}, Height: {height_list[index]} in, "
              f"Weight: {weight_list[index]} lbs")

        choice = input("Update your info? (y/n): ").strip().lower()
        if choice == "y":
            update_user(index, age_list, height_list, weight_list)
            save_all(name_list, age_list, height_list, weight_list)
            print("Your info has been updated!")

    bmi_list = calculate_bmi(weight_list, height_list)
    category_list = compare_bmi_with_reference(bmi_list, age_list)
    results = tell_user_result(name_list, bmi_list, category_list)

    print()
    print(results[index])
    print("Age:", age_list[index])
    print("Height:", height_list[index], "in")
    print("Weight:", weight_list[index], "lbs")

    print()
    print("Reference ranges (adult BMI):")
    print("  Under 18.5   Underweight")
    print("  18.5 - 24.9  Healthy")
    print("  25.0 - 29.9  Overweight")
    print("  30.0+        Obese")


if __name__ == "__main__":
    main()