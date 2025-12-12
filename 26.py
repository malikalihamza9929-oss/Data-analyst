import pandas as pd

# Student data
data = {
    "name": [
        "Ahmed", "Ali", "Hammad", "Ahsan", "Bilal",
        "Hassan", "Hussain", "Umer", "Usman", "Yahya",
        "Zaid", "Hamza", "Daniyal", "Ibrahim", "Ismail",
        "Imran", "Talha", "Khalid", "Saad", "Salman",
        "Rayan", "Rehan", "Faisal", "Farhan", "Noman",
        "Shahzaib", "Shahmeer", "Arham", "Ayaan", "Ammar",
        "Hashir", "Huzaifa", "Junaid", "Kamil", "Kamran",
        "Moiz", "Naveed", "Rayyan", "Suleman", "Usaid",
        "Yasir", "Zubair", "Zeeshan", "Taha", "Sameer",
        "Jibran", "Arslan", "Furqan", "Sarim", "Azlan"
    ],
    "class": [
        "10th","9th","8th","7th","6th","10th","9th","8th","7th","6th",
        "10th","9th","8th","7th","6th","10th","9th","8th","7th","6th",
        "10th","9th","8th","7th","6th","10th","9th","8th","7th","6th",
        "10th","9th","8th","7th","6th","10th","9th","8th","7th","6th",
        "10th","9th","8th","7th","6th","10th","9th","8th","7th","6th"
    ],
    "marks": [
        85, 90, 78, 88, 92, 75, 69, 95, 80, 77,
        91, 84, 73, 89, 67, 96, 82, 79, 88, 94,
        72, 90, 85, 68, 93, 81, 76, 87, 95, 70,
        89, 83, 78, 91, 74, 86, 92, 80, 69, 88,
        75, 84, 97, 66, 90, 82, 79, 85, 93, 71
    ]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# User Input
name_input = input("Enter your name: ")

# Search student
student = df[df["name"].str.lower() == name_input.lower()]  # case insensitive

# #if not student.empty:
# print("\nStudent Found:")
print(student[["name","class","marks"]])
# #else:
#   #  print("Name not found.")
