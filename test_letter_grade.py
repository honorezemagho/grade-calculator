from grades import letter_grade


def letter_grade():
    assert letter_grade(85) == "A"


def test_grade_b():
    assert letter_grade(75) == "B"


def test_grade_c():
    assert letter_grade(65) == "C"


def test_grade_d():
    assert letter_grade(55) == "D"


def test_grade_f():
    assert letter_grade(30) == "F"
