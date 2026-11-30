# Day 2: Student Performance Analyzer (OOP Refactor)

## Short Design Note
Day 1 code was refactored into a `Student` class and reusable functions.

### Class Structure: `Student`
- Attributes:
  - `name`: student name (cannot be empty).
  - `subject_names`: list of subject names.
  - `marks_list`: list of marks.
- Methods:
  - `add_marks(sub, marks)`: checks that marks are between 0 and 100, raises `ValueError` if invalid.
  - `calculate_total()`: loops over marks and returns total.
  - `calculate_average()`: calculates average percentage, raises `ValueError` if no marks were added (handles missing data).
  - `get_grade()`: returns grade A, B, C, D, or F.
  - `get_result()`: returns Pass or Fail.

### Exception Handling
- Handles invalid marks outside 0 to 100.
- Handles missing data when calculating average with no subjects.
- Re-prompts the user in the CLI on invalid input instead of crashing.

---

## How to Run

Run program:
```bash
python main.py
```

Run test cases:
```bash
python test_cases.py
```

---

## Sample Run

```text
Enter student name: Rahul
Enter number of subjects: 3

Enter subject name: Maths
Enter marks (0-100): 95

Enter subject name: Physics
Enter marks (0-100): 80

Enter subject name: Chemistry
Enter marks (0-100): 65

Student Report
Student Name: Rahul
No of Subjects: 3
Maths : 95.0
Physics : 80.0
Chemistry : 65.0
Total Marks: 240.0
Average Percentage: 80.0 %
Grade: B
Final Result: Pass
```

## Test Cases Output

```text
Test 1 - Total: 170
Test 1 - Average: 85.0
Test 1 - Grade: B
Test 1 - Result: Pass
Test 2 - Caught error: Marks must be between 0 and 100
Test 3 - Caught error: Marks must be between 0 and 100
Test 4 - Caught error: No marks added
Test 5 - Caught error: Student name cannot be empty
```
