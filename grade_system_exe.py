student_marks={"jenny":92 , "harry":78 , "dimpy":56 , "rahul":41 , "aniket":99 , "prem":34}
student_grades={}

user = str(input('Enter your profession :')).lower()
if user=="teacher":
    student=str(input("Enter the name of the student :"))
    marksof=int(input("Enter the marks of pupil:"))
    student_marks[student]=marksof
    print(f"The list of students is {student_marks}")
    
elif user=="student":   
     
    for i in student_marks:
        marks=student_marks[i]
        if marks>=91:
            student_grades[i]="A+"
        elif 81<marks<=90:
            student_grades[i]="A"
        elif 71<=marks<=80:
            student_grades[i]="B+"
        elif 61<=marks<=70:
            student_grades[i]="B"
        elif 51<=marks<=60:
            student_grades[i]="C"  
        elif 41<=marks<=50:
            student_grades[i]="D" 
        else:
            student_grades[i]="F"             
            
    name = str(input('Enter your name :'))

    if name in student_grades:
        grade=student_grades[name]
        print(f"{name} your grade is {grade} ")
        next = str(input(("If you want to see your marks , enter YES or NO : "))).lower()
        if next=="yes":
            if name in student_marks:
                marks_1=student_marks[name]
                print(f"{name} your marks is {marks_1} ") 
    else:
        print("Thank you")      
print("Little Flowers School")                      



        