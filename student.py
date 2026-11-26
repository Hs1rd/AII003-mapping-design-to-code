class Student:
    PASSING_AVERAGE = 50.0

    def __init__(self, student_id, name, age, major):
        if not isinstance(student_id, int) or student_id <= 0:
            raise ValueError("student_id must be a positive integer")
        if not name or not name.strip():
            raise ValueError("name cannot be empty")
        if not isinstance(age, int) or age <= 0:
            raise ValueError("age must be a positive integer")

        self.student_id = student_id
        self.name = name.strip()
        self.age = age
        self.major = major
        self.grades = {}

    def add_grade(self, course, grade):
        """Add or update a grade (0-100) for a course."""
        if not 0 <= grade <= 100:
            raise ValueError("grade must be between 0 and 100")
        self.grades[course] = grade

    def get_grade(self, course):
        """Return the grade for a course, or None if not found."""
        return self.grades.get(course)

    def get_average(self):
        """Return the average of all grades (0.0 if there are none)."""
        if not self.grades:
            return 0.0
        return sum(self.grades.values()) / len(self.grades)

    def is_passing(self):
        """True if the average grade is at least PASSING_AVERAGE."""
        return self.get_average() >= self.PASSING_AVERAGE

    def get_info(self):
        """Return a readable summary of the student."""
        return (f"ID: {self.student_id}, Name: {self.name}, Age: {self.age}, "
                f"Major: {self.major}, Average: {self.get_average():.2f}")


if __name__ == "__main__":
    s = Student(1, "Charlie Chaplin", 20, "Software Engineering")
    s.add_grade("Software Testing", 85)
    s.add_grade("Requirements Analysis", 90)
    print(s.get_info())
    print("Passing:", s.is_passing())


