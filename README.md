# Student Class - Design to Code

A simple example of mapping a UML class diagram to Python code.

## Class Diagram

```mermaid
classDiagram
    class Student {
        -int student_id
        -str name
        -int age
        -str major
        -dict grades
        +add_grade(course, grade) void
        +get_grade(course) float
        +get_average() float
        +is_passing() bool
        +get_info() str
    }
```

## Design to Code Mapping

| Design element | Code |
|---|---|
| Class `Student` | `class Student` in `student.py` |
| Attributes (`student_id`, `name`, `age`, `major`, `grades`) | Instance variables set in `__init__` |
| Operations (`add_grade`, `get_grade`, `get_average`, `is_passing`, `get_info`) | Methods of the class |

## Files

- `student.py` - the Student class
- `test_cases.py` - test cases for the Student class

## Run

```bash
python student.py
python -m unittest test_cases.py -v
```
