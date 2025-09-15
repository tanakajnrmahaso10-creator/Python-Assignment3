# TANAKA MAHASO R221761H


# 1. classify_number

def classify_number():
    while True:
        try:
            num = int(input("Q1 - Enter an integer: "))
            if num > 0:
                return "Positive"
            elif num < 0:
                return "Negative"
            else:
                return "Zero"
        except ValueError:
            print("Invalid input! Please enter an integer.")



# 2. calculate_average

def calculate_average(*args):

    if len(args) == 0:
        return 0
    return sum(args) / len(args)



# 3. safe_input

def safe_input():
    while True:
        try:
            return int(input("Q3 - Enter a valid number: "))
        except ValueError:
            print("Error: Please enter a valid integer!")



# 4. File Handling

def file_operations():
    names = ["Alice", "Bob", "Charlie", "Diana"]
    with open("names.txt", "w") as file:
        for name in names:
            file.write(name + "\n")

    with open("names.txt", "r") as file:
        return [line.strip() for line in file]



# 5. Lambda & Map

def convert_temperatures():
    celsius = [0, 20, 37, 100]
    fahrenheit = list(map(lambda c: c * 9 / 5 + 32, celsius))
    return celsius, fahrenheit



# 6. divide_numbers

def divide_numbers(numerator, denominator):
    try:
        return numerator / denominator
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed!"
    except TypeError:
        return "Error: Both numerator and denominator must be numbers!"



# 7. Custom Exception

class NegativeNumberError(Exception):
    pass


def check_positive(number):
    if number < 0:
        raise NegativeNumberError("Negative number detected!")
    return True



# 8. Random Numbers Average

import random
def random_numbers_average():
    numbers = [random.randint(1, 100) for _ in range(10)]
    avg = sum(numbers) / len(numbers)
    return numbers, avg



# 9. Regular Expressions

import re
def regex_tasks():
    results = {}

    text = "Contact us at support@joshmuko.com or admin@mail.org"
    results["emails"] = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)

    date = "2025-09-14"
    results["date_valid"] = bool(re.match(r"^\d{4}-\d{2}-\d{2}$", date))

    sentence = "Python inopasika. Python is great!"
    results["replaced"] = re.sub(r"Python", "Java", sentence)

    results["split"] = re.split(r"\W+", "Hello@World#Python3")

    return results

3

# 10. Client-Server (instructions only)

def client_server_info():
    return "See server.py and client.py code in assignment for demonstration."



# 11. API & SQLite Explanation

def explain_api_sqlite():
    return {
        "API": "An API allows communication between software systems. Example (GET request):\n\n"
               "import requests\nresponse = requests.get('https://api.example.com/data')\nprint(response.json())",
        "SQLite": "Steps:\n1. import sqlite3\n2. connect to DB\n3. create cursor\n4. execute SQL\n5. commit\n6. close\n\n"
                  "Example:\nimport sqlite3\nconn = sqlite3.connect('mydatabase.db')\ncursor = conn.cursor()\n"
                  "cursor.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER, name TEXT)')\n"
                  "conn.commit()\nconn.close()"
    }



# MAIN PROGRAM

if __name__ == "__main__":
    print("\nQ1:", classify_number())
    print("Q2 Average:", calculate_average(10, 20, 30))
    print("Q3:", safe_input())
    print("Q4 Names from file:", file_operations())
    c, f = convert_temperatures()
    print("Q5 Celsius:", c, "=> Fahrenheit:", f)
    print("Q6 Division:", divide_numbers(10, 2))
    try:
        check_positive(-5)
    except NegativeNumberError as e:
        print("Q7:", e)
    nums, avg = random_numbers_average()
    print("Q8 Numbers:", nums, "Average:", avg)
    print("Q9 Regex tasks:", regex_tasks())
    print("Q10:", client_server_info())
    print("Q11:", explain_api_sqlite())
