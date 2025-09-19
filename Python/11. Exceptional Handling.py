try:
    grade = int(input("Enter the Grade (0–100): "))

    if grade < 0 or grade > 100:
        raise ValueError("Grade must be between 0 and 100.")

    if 90 <= grade <= 100:
        print("A")
    elif 80 <= grade < 90:
        print("B")
    elif 70 <= grade < 80:
        print("C")
    elif 60 <= grade < 70:
        print("D")
    else:
        print("F")

except Exception as e:
    print("Invalid input:", e)
