#24331A05D4
#sorting and slicing in pandas
import pandas as pd
n=int(input("Enter number of records: "))
names=[]
ages=[]
marks=[]
for i in range(n):
    print("\nEnter details of student", i+1)
    name=input("Enter Name: ")
    age=int(input("Enter Age: "))
    mark=int(input("Enter Marks: "))
    names.append(name)
    ages.append(age)
    marks.append(mark)
data={"Name": names,"Age": ages,"Marks": marks}
df=pd.DataFrame(data)
print("\nOriginal DataFrame:")
print(df)
sorted_age=df.sort_values(by="Age")
print("\nDataFrame sorted by Age:")
print(sorted_age)
sorted_marks=df.sort_values(by="Marks", ascending=False)
print("\nDataFrame sorted by Marks (Descending):")
print(sorted_marks)
print("\nFirst 2 rows using slicing:")
print(df[0:2])
print("\nSlicing rows 1 to 3 and columns Name and Marks:")
print(df.loc[1:3,["Name","Marks"]])