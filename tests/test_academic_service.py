from app.services.academic_service import (
    calculate_gpa,
    validate_enrollment
)


def test_calculate_gpa():
    grades = [
        {"grade_point": 8, "credits": 4},
        {"grade_point": 9, "credits": 3}
    ]

    assert calculate_gpa(grades) == 8.43


def test_calculate_gpa_empty():
    assert calculate_gpa([]) == 0.0


def test_validate_enrollment_success():
    course = {
        "course_id": 101,
        "credits": 4,
        "semester": 1
    }

    valid, message = validate_enrollment(1, course, [])

    assert valid is True
    assert message == "Enrollment is valid."


def test_validate_enrollment_credit_limit():
    course = {
        "course_id": 103,
        "credits": 4,
        "semester": 1
    }

    enrollments = [
        {
            "student_id": 1,
            "course_id": 101,
            "credits": 10,
            "semester": 1
        },
        {
            "student_id": 1,
            "course_id": 102,
            "credits": 6,
            "semester": 1
        }
    ]

    valid, message = validate_enrollment(1, course, enrollments)

    assert valid is False
    assert message == "Maximum 18 credits allowed per semester."


def test_validate_duplicate_enrollment():
    course = {
        "course_id": 101,
        "credits": 4,
        "semester": 1
    }

    enrollments = [
        {
            "student_id": 1,
            "course_id": 101,
            "credits": 4,
            "semester": 1
        }
    ]

    valid, message = validate_enrollment(1, course, enrollments)

    assert valid is False
    assert message == "Student is already enrolled in this course."
