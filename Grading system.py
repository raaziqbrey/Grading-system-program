def grade(mark):
    if mark < 0 or mark > 100:
        return "Invalid mark. Please enter a percentage between 0 and 100."
    elif mark >= 80:
        return "7"
    elif mark >= 60:
        return "6"
    elif mark >= 50:
        return "5"
    elif mark >= 40:
        return "4"
    elif mark >= 30:
        return "3"
    elif mark >= 20:
        return "2"
    else:
        return "1"

def main():
    invalid_mark = True
    while invalid_mark:
        try:
            mark = int(input("Enter the student's mark as a percentage: "))
            result = grade(mark)
            print(f"The student's result is: {result}.")
            invalid_mark = False
        except ValueError:
            print("Please enter a numerical values only.")
main()