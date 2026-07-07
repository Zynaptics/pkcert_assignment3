# ============================================
# PART B - FILE HANDLING & DATA PROCESSING
# ============================================
import csv
import json

# --------------------------------------------
# 1. Read, write, append text files
# --------------------------------------------
print("---- 1. Text File Handling ----")

with open("sample.txt", "w") as f:
    f.write("This is line 1.\n")
    f.write("This is line 2.\n")

with open("sample.txt", "a") as f:
    f.write("This is an appended line.\n")

with open("sample.txt", "r") as f:
    content = f.read()
print("File content:\n" + content)


# --------------------------------------------
# 2. Exception Handling
# --------------------------------------------
print("---- 2. Exception Handling ----")

def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
        return None
    except TypeError:
        print("Error: Invalid input types.")
        return None
    else:
        print("Division successful.")
        return result
    finally:
        print("Divide operation attempted.")

print("10 / 2 =", safe_divide(10, 2))
print("10 / 0 =", safe_divide(10, 0))

try:
    with open("does_not_exist.txt", "r") as f:
        f.read()
except FileNotFoundError:
    print("Error: The file you tried to open does not exist.")


# --------------------------------------------
# 3. Read and display CSV and JSON
# --------------------------------------------
print("---- 3. CSV and JSON Handling ----")

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Age", "Course"])
    writer.writerow(["Ali", 22, "AI"])
    writer.writerow(["Sara", 21, "Software Development"])
    writer.writerow(["Bilal", 23, "Machine Learning"])

print("CSV Contents:")
with open("students.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

data = {
    "interns": [
        {"name": "Ali", "age": 22, "course": "AI"},
        {"name": "Sara", "age": 21, "course": "Software Development"}
    ]
}
with open("interns.json", "w") as f:
    json.dump(data, f, indent=4)

print("\nJSON Contents:")
with open("interns.json", "r") as f:
    loaded_data = json.load(f)
print(loaded_data)

for intern in loaded_data["interns"]:
    print(f"Name: {intern['name']}, Age: {intern['age']}, Course: {intern['course']}")
