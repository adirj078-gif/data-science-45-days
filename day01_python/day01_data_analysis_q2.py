marks_a = "80"
marks_b = "90"
marks_c = "75"
marks_d = "85"
marks_e = "70"

# converting all of them into integers

marks_a = int(marks_a)
marks_b = int(marks_b)
marks_c = int(marks_c)
marks_d = int(marks_d)
marks_e = int(marks_e)

total_marks = marks_a + marks_b + marks_c + marks_d + marks_e

average_marks = total_marks/5

# print(f"The average of the marks is : {average_marks}")
print(f"Total Marks: {total_marks}")
print(f"Average Marks: {average_marks:.2f}")
