import pandas as pd
df = pd.read_csv("data/students.csv")
def show_basic_info():
    print("\nDataset Preview:")
    print(df.head())

    print("\nStatistics:")
    print(df.describe())

def top_student():
    df["Total"] = df["Math"] + df["Science"] + df["English"]

    topper = df.loc[df["Total"].idxmax()]

    print("\nTop Studnet:")
    print(topper)

def average_marks():
    print("\nAverage Marks:")
    print(df[["Math", "Science", "English"]].mean())