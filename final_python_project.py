#This is my final python script for CS 1030. It is a simple BMI calculator for trainers to use to quickly claculate clients BMI to see where the client is at in terms of their health.

def get_client_info():
    name = input("Please enter your name: ")
    height = float(input("Please enter your height in inches: "))
    weight = float(input("Please enter your weight in pounds: "))
    age = int(input("Please enter your age: "))
    return name, height, weight, age
height_list = []
weight_list = []
age_list = []
