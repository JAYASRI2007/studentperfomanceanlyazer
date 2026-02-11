original_marks = []
updated_marks = []
valid_count = 0
fail_count = 0
name = input("Enter your name: ")
name_length = 0
for char in name:
    name_length = name_length+1
if  name_length % 2 == 0:
    bonus = 2
else:
    bonus = 3
n = int(input("Enter your number of students : "))
for i in range(n):
    mark_input = int(input("Enter your marks : "))
    original_marks = original_marks +[mark_input]
for mark in original_marks:
    if mark < 0 or mark > 100 :
        category = "Invalid"
        updated_marks = updated_marks + [mark]
    else:
        valid_count = valid_count + 1
        processed_marks =  mark +bonus
        updated_marks = updated_marks + [processed_marks]
        if processed_marks >=90 :
           category = " Execllent"
        elif 75 <= processed_marks:
           category = " Very Good"
        elif processed_marks >= 60:
           category = " Good"
        elif processed_marks >= 40:
           category = " Average"
        else:
           category = "fail"
           fail_count = fail_count + 1
    print("Mark:" , mark, ":" , category)
print(" Original marks list :", original_marks)
print(" Updated marks list :", updated_marks)
print("Total Valid Students :", valid_count)
print("Total Failed Students :", fail_count)