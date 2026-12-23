"""Grade calculator: average mark and letter grade for a list of marks."""
import sys


def average(marks):
    
    return sum(marks) / len(marks)


def letter_grade(mark):
    
    if mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "F"


if __name__ == "__main__":
    marks = [float(m) for m in sys.argv[1:]]
    if not marks:
        sys.exit("Usage: python grades.py MARK [MARK ...]")
    result = average(marks)
    print(f"Average: {result:.2f}")
    print(f"Grade:   {letter_grade(result)}")
