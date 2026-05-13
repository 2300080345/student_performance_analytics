import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

df = pd.read_csv("data/students.csv")

def pred_score():
    X = df[["Hours_Studied", "Attendance"]]

    y = (df['Math'] + df["Science"] + df["English"])/3
    X_train, X_test, y_train, y_test = train_test_split(X, y, train_size = 0.2, random_state=42)
    model = LinearRegression()
    model.fit(X_train, y_train)
    new_student = pd.DataFrame([[8, 90]], columns = ["Hours_Studied", "Attendance"])
    pred = model.predict(new_student)
    print("\nPredicted Average Marks:")
    print(pred[0])