def calculate_gpa(grades):
    """
    Calculate GPA using grade points and course credits.
    """
    if not grades:
        return 0.0

    total_points = 0
    total_credits = 0

    for grade in grades:
        points = grade["grade_point"]
        credits = grade["credits"]

        total_points += points * credits
        total_credits += credits

    if total_credits == 0:
        return 0.0

    return round(total_points / total_credits, 2)


def validate_enrollment(student_id, course, enrollments):
    """
    Check duplicate enrollment and semester credit limit.
    """
    if any(
        enrollment["student_id"] == student_id
        and enrollment["course_id"] == course["course_id"]
        and enrollment["semester"] == course["semester"]
        for enrollment in enrollments
    ):
        return False, "Student is already enrolled in this course."

    current_credits = sum(
        enrollment["credits"]
        for enrollment in enrollments
        if enrollment["student_id"] == student_id
        and enrollment["semester"] == course["semester"]
    )

    if current_credits + course["credits"] > 18:
        return False, "Maximum 18 credits allowed per semester."

    return True, "Enrollment is valid."
