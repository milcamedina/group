# ============================================
# CSC 111 – Introduction to Computing
# Assignment: [Sequences, Selections, Loops]
# Student Name: [Milca Medina]
# Study buddy: Trenton, Obinna# 3. ITERATION - Loops (Pattern + Countdown)
# Z Number: Z91881809
# Date: [2025-10-01]
# Instructor: Prof. Felicity M. Weed Jackson
#File Name: grouphw.js <------ (change this based on assignment instructions!)
# ============================================
#* Description:
#This program [briefly describe what the program does].
#It uses [mention key JavaScript concepts used, e.g., variables, loops, functions].

#* How it works:
#[Explain the logic or flow of the program in simple terms.
#For example: "The program asks the user for ___ input, performs a ____ calculation,3and then displays the result in the console or on the webpage."]


# Reflection:
#[Write 2–3 sentences about what you learned, what was challenging,
#or what you found interesting about this assignment.]

# ============================================

# [start coding here]

# 1. SEQUENCE
print("1. SEQUENCE EXAMPLE")
grades = [82, 90, 88, 98, 92]
total = 0

for grade in grades:
    total += grade

average = total / len(grades)

# 2. SELECTION - Decision making with if/else
print("2. SELECTION EXAMPLE")
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"
print(f"Letter Grade: {grade}\n")

# 3. Loops Example
print("3. ITERATION EXAMPLE")

# Pattern pritting based on students grade
print("Pattern Example (Letter Grade Triangle)")
for i in range(1, 6):  # 5 rows
    print(letter_grade * i)

print () #Blank Line for spacing

# Countdown based on average grade
print("Countdown Example (From Average):")
start = int(average // 1) # use whole number part of average
for num in range(start, 0, -10): # count down by 10 
    print(num)
print("End of Countdown!\n")
