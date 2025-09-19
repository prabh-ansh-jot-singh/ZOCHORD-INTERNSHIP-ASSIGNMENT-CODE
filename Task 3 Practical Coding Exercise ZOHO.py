# Task 3: Practical Coding Exercise
# Program to take user input (name and age) and print a greeting message

def main():
    # Taking user input
    name = input("Enter your name: ").strip()
    age = input("Enter your age: ").strip()
    
    # Input validation for age
    if not age.isdigit():
        print("Invalid age! Please enter a number.")
        return
    
    # Displaying a greeting message
    print(f"Hello {name}, you are {age} years old. Welcome to ZoChord Internship Assignment!")

if __name__ == "__main__":
    main()
