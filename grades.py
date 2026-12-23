"""Grade calculator: average mark and letter grade for a list of marks."""


def average(marks):
    """Return the average of a list of marks."""
    if not marks:
        raise ValueError("At least one mark is required.")
    return sum(marks) / len(marks)


def letter_grade(mark):
    """Return the letter grade for a mark out of 100."""
    if mark >= 80:
        return "A"
    if mark >= 70:
        return "B"
    if mark >= 60:
        return "C"
    if mark >= 50:
        return "D"
    return "F"


if __name__ == "__main__":
    marks = [80, 90, 100]
    avg = average(marks)
    print(f"Average: {avg:.2f}, Grade: {letter_grade(avg)}")
