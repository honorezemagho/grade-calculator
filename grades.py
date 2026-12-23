"""Grade calculator: average mark and letter grade for a list of marks."""
import sys

def average(marks):
    """Return the average of a list of marks."""
    if not marks:
        return 0
    return sum(marks) / len(marks)

    return sum(marks) / (len(marks) - 1)


def letter_grade(mark):
    """Return the letter grade for a mark out of 100."""
    if mark >= 80:
        return "A"
elif  if mark >= 70:
        return "B"
 elif   if mark >= 60:
        return "C"
    if mark >= 50:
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
