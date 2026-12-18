import csv
from src.grades import calculate_percentage,get_grade

with open("data/students.csv") as file:
    reader = csv.DictReader(file)
    total_students = 0
    Avg_percentage = 0
    pass_count = 0
    fail_count = 0
    topper_name = ""
    topper_percentage = 0
    lowest_person = 100
    lowest_person_name = ""

    report_lines = []

    for row in reader:
        name = row["name"]
        
        try:
            marks = float(row["marks"])

            if marks < 0 or marks > 500:
                mark_exceeded = f"{name}:  Marks exceed limits 0-500"
                report_lines.append(mark_exceeded)
           
            else:
                percentage = calculate_percentage(marks)
                grade = get_grade(percentage)
                std_data = f"{name} : {percentage:.2f} - Grade: {grade}"
                report_lines.append(std_data)
                if percentage > topper_percentage:
                    topper_percentage = percentage
                    topper_name = name
                if percentage < lowest_person:
                    lowest_person = percentage
                    lowest_person_name = name

                total_students += 1
                Avg_percentage += percentage
                if percentage >= 50:
                    pass_count += 1        
                else:
                    fail_count += 1

        except ValueError:
            Invalid_marks = name + ": Invalid Marks"
            report_lines.append(Invalid_marks)
    T_std = f"Total Students: { total_students}"
    report_lines.append(T_std)
    avg_per = f"Avg Percentage: {(Avg_percentage/total_students):.2f}"
    report_lines.append(avg_per)
    pas = f"Pass Count: { pass_count}"
    report_lines.append(pas)
    fail = f"Fail Count: { fail_count}"
    report_lines.append(fail)
    toper = f"Topper name:{ topper_name}"
    report_lines.append(toper)
    top_per = f"Topper Percentage:  {topper_percentage}"
    report_lines.append(top_per)
    low_per = f"Lowest_student_percentage : {lowest_person}"
    report_lines.append(low_per)
    low_name = f"Lowest_student_name :  {lowest_person_name}"
    report_lines.append(low_name)

    import os 
    os.makedirs("outputs",exist_ok=True)
    with open("outputs/report.txt","w") as out:
        out.write("\n".join(report_lines))

    print("\n".join(report_lines))


        
