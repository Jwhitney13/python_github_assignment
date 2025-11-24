# Study Time Tracker Program
# This program asks the user for their daily study hours,
# calculates weekly study hours, and includes error handling.

print("Welcome to my Python program!")

# Ask the user for input
hours = input("How many hours did you study today? ")

# Error handling for non-numeric input
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number next time.")
    exit()

# Perform a calculation
weekly_hours = hours * 7

# Display the result
print(f"You are on track to study {weekly_hours} hours this week! Great job!")