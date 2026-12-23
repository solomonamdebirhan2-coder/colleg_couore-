print("=============🚀🚀🚀🚀🚀🚀🚀🚀🚀=====================")
print("WELL COME TO MY DATA SCINCE JURNY 🚀")

mark=[78,90,67,45,89,90,78,56,45,67]
average=sum(mark)/len(mark)
print(f"Average of marks is : {average}")
students = ["Abel", "Sara", "Miki", "Hana", "Robel"]

marks = [45, 85, 75, 92, 35]

# Calculate average
average = sum(marks) / len(marks)

# Find highest mark
highest = max(marks)

# Find lowest mark
lowest = min(marks)

print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)

# Identify students who passed
for i in range(len(students)):
    if marks[i] >= 50:
        print(students[i], "Passed")
    else:
        print(students[i], "Failed")
import numpy as np
a= [1,2,3]
b=[[1,2],[3,4]]
print(np.array(a))
print(np.array(b))
import pandas as pd
data={"name":["solomon",'abebe','mulugeta'],'age':[23,34,45],'city':['addis ababa','bahir dar','mekele']}
df=pd.DataFrame(data)
print(df)