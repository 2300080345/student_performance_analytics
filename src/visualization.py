import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("data/students.csv")
def math_marks_graph():
    plt.figure(figsize=(8,5))

    plt.bar(df["Name"], df["Math"])

    plt.xlabel("Students")
    plt.ylabel("Math Marks")
    plt.title("Math Performance")

    plt.savefig("graphs/math_marks.png")

    plt.show()

def correlation_heatmap():
    plt.figure(figsize=(8,5))

    sns.heatmap(df.corr(numeric_only=True), annot=True)

    plt.title("Correlation Heatmap")
    plt.savefig("graphs/heatmap.png")
    plt.show()