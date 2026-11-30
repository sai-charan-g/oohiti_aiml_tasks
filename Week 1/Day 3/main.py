import csv
import json

raw_file = "students_raw.csv"
clean_file = "cleaned_students.csv"
error_file = "error_report.json"

valid_records = []
error_records = []

with open(raw_file, "r") as file:
    reader = csv.reader(file)
    header = next(reader)
    
    row_num = 1
    for row in reader:
        row_num = row_num + 1
        
        if len(row) < 5:
            error_records.append({
                "row_number": row_num,
                "data": row,
                "reason": "Missing columns"
            })
            continue

        student_id = row[0].strip()
        name = row[1].strip()
        maths_str = row[2].strip()
        science_str = row[3].strip()
        english_str = row[4].strip()

        if student_id == "" or name == "":
            error_records.append({
                "row_number": row_num,
                "data": row,
                "reason": "Student ID or Name cannot be empty"
            })
            continue

        try:
            maths = float(maths_str)
            science = float(science_str)
            english = float(english_str)
        except ValueError:
            error_records.append({
                "row_number": row_num,
                "data": row,
                "reason": "Marks must be numeric"
            })
            continue

        if maths < 0 or maths > 100 or science < 0 or science > 100 or english < 0 or english > 100:
            error_records.append({
                "row_number": row_num,
                "data": row,
                "reason": "Marks must be between 0 and 100"
            })
            continue

        total = maths + science + english
        average = round(total / 3, 2)
        
        if average >= 40:
            status = "Pass"
        else:
            status = "Fail"

        valid_records.append([student_id, name, maths, science, english, total, average, status])

clean_header = ["student_id", "name", "maths", "science", "english", "total", "average", "status"]

with open(clean_file, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(clean_header)
    writer.writerows(valid_records)

with open(error_file, "w") as file:
    json.dump(error_records, file, indent=4)

print("Pipeline Finished")
print("Total rows read:", row_num - 1)
print("Clean records saved:", len(valid_records))
print("Errors logged:", len(error_records))
