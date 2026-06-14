import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

df["total"] = df.iloc[:,1:6].sum(axis=1)
df["percentage"]=df["total"]/5



def grade(p):

    if p >= 90:

        return "A+"

    elif p >= 80:

        return "A"

    elif p >= 70:

        return "B"

    elif p >= 60:

        return "C"

    elif p >= 50:

        return "D"

    else:

        return "Fail"

df["grade"]=df["percentage"].apply(grade)

# Show final table

print("\n =============Student Report ===================")
print(df)


# topper
topper = df.loc[df["percentage"].idxmax()]
print("\n Topper:", topper["name"])

# class Average
print("\n Class Average:",df["percentage"].mean())

# Visualization 1: Student Percentage Comparision")

plt.figure()
plt.bar(df["name"],df["percentage"])
plt.title("Student Performance Comparision")
plt.xlabel("Students")
plt.ylabel("Percentage")
plt.show()

# Visualization 2: Grade Distribution
plt.figure()
df["grade"].value_counts().plot(kind="pie",autopct = "%1.1f%%")
plt.title("Grade Distribution")
plt.show()