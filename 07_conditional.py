marks=int(input("Enter your marks"))
if(marks<=100 and marks>=90):
    grade="Excelent"
elif(marks<=90 and marks>=80):
    grade="Great"
elif(marks<=80 and marks>=70):
    grade="Good"
elif(marks<=70 and marks>=60):
    grade="Average"
elif(marks<=60 and marks>=50):
    grade="okay marks"
elif(marks<=50 and marks>=40):
    grade="below average"
elif(marks<=40 and marks>=30):
    grade="failed"