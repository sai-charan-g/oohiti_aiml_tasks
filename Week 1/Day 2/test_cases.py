from main import Student

# Test 1: normal student calculation
s1 = Student("John")
s1.add_marks("Maths", 90)
s1.add_marks("Science", 80)
print("Test 1 - Total:", s1.calculate_total())
print("Test 1 - Average:", s1.calculate_average())
print("Test 1 - Grade:", s1.get_grade())
print("Test 1 - Result:", s1.get_result())

# Test 2: marks greater than 100
try:
    s2 = Student("Alice")
    s2.add_marks("Maths", 120)
except ValueError as e:
    print("Test 2 - Caught error:", e)

# Test 3: negative marks
try:
    s3 = Student("Bob")
    s3.add_marks("Physics", -10)
except ValueError as e:
    print("Test 3 - Caught error:", e)

# Test 4: missing marks data
try:
    s4 = Student("Charlie")
    s4.calculate_average()
except ValueError as e:
    print("Test 4 - Caught error:", e)

# Test 5: empty student name
try:
    s5 = Student("")
except ValueError as e:
    print("Test 5 - Caught error:", e)
