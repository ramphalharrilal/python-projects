"""Create and display a gradebook using Python collections."""

COURSES = ("Programming Fundamentals", "Data Structures", "Database Basics")


def build_gradebook() -> dict[str, dict[str, object]]:
    """Build grade records from related lists using zip."""
    student_ids = ["ST1001", "ST1002", "ST1003", "ST1004"]
    names = ["Ava Thompson", "Noah Williams", "Maya Chen", "Liam Brooks"]
    score_rows = [
        [92, 88, 95],
        [84, 79, 86],
        [97, 94, 91],
        [76, 82, 80],
    ]

    gradebook: dict[str, dict[str, object]] = {}

    for student_id, name, scores in zip(student_ids, names, score_rows):
        gradebook[student_id] = {
            "name": name,
            "scores": dict(zip(COURSES, scores)),
        }

    return gradebook


def calculate_average(scores: dict[str, int]) -> float:
    """Return the average of a student's course scores."""
    return sum(scores.values()) / len(scores)


def get_letter_grade(average: float) -> str:
    """Convert a numeric average into a letter grade."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def display_gradebook(
    gradebook: dict[str, dict[str, object]],
) -> None:
    """Display every student and course score."""
    print("===== Student Gradebook =====")

    for position, (student_id, record) in enumerate(
        gradebook.items(),
        start=1,
    ):
        name = str(record["name"])
        scores = record["scores"]
        if not isinstance(scores, dict):
            continue

        average = calculate_average(scores)

        print(f"\n{position}. {name} ({student_id})")
        for course, score in scores.items():
            print(f"   {course}: {score}")
        print(f"   Average: {average:.2f}")
        print(f"   Letter grade: {get_letter_grade(average)}")


def display_course_summary(
    gradebook: dict[str, dict[str, object]],
) -> None:
    """Display the class average for each course."""
    print("\n===== Course Summary =====")

    for course in COURSES:
        course_scores = []
        for record in gradebook.values():
            scores = record["scores"]
            if isinstance(scores, dict):
                course_scores.append(scores[course])

        course_average = sum(course_scores) / len(course_scores)
        print(f"{course}: {course_average:.2f}")


def main() -> None:
    """Run the gradebook demonstration."""
    gradebook = build_gradebook()
    display_gradebook(gradebook)
    display_course_summary(gradebook)


if __name__ == "__main__":
    main()
