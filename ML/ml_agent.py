import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

class MLAgent:
    def python_basics(self):
        print("📘 Module 1: Python Basics")
        numbers = [1, 2, 3, 4, 5]
        arr = np.array(numbers)
        print("List:", numbers)
        print("Array:", arr)
        print("Mean:", np.mean(arr))
        print("Reshape:\n", arr.reshape(5,1))

        # Quiz
        print("\n📝 Quiz: What is the mean of [10, 20, 30] using NumPy?")
        answer = input("Your answer: ")
        correct = np.mean([10,20,30])
        if str(correct) == answer.strip():
            print("✅ Correct! The mean is", correct)
        else:
            print("❌ Not quite. The mean is", correct)

    def pandas_basics(self):
        print("📘 Module 2: Pandas Basics")
        data = {'Name': ['Alice','Bob','Charlie'], 'Score':[85,90,78]}
        df = pd.DataFrame(data)
        print("DataFrame:\n", df)
        print("Average Score:", df['Score'].mean())

        # Quiz
        print("\n📝 Quiz: What function do we use to read a CSV file in Pandas?")
        answer = input("Your answer: ")
        if answer.strip().lower() == "read_csv":
            print("✅ Correct! It's pd.read_csv().")
        else:
            print("❌ Try again. The correct answer is pd.read_csv().")

    def visualization(self):
        print("📘 Module 3: Visualization")
        x = np.linspace(0,10,100)
        y = np.sin(x)
        plt.plot(x,y)
        plt.title("Sine Wave")
        plt.show()

        # Quiz
        print("\n📝 Quiz: Which library is commonly used for plotting in Python?")
        answer = input("Your answer: ")
        if answer.strip().lower() in ["matplotlib", "seaborn"]:
            print("✅ Correct!")
        else:
            print("❌ The correct answer is Matplotlib (or Seaborn).")

    def linear_regression(self):
        print("📘 Module 4: Linear Regression")
        X = np.array([[1],[2],[3],[4]])
        y = np.array([2,4,6,8])
        model = LinearRegression().fit(X,y)
        print("Prediction for 5:", model.predict([[5]]))

        # Quiz
        print("\n📝 Quiz: What does linear regression try to fit?")
        answer = input("Your answer: ")
        if "line" in answer.lower():
            print("✅ Correct! It fits a line to data.")
        else:
            print("❌ Not quite. Linear regression fits a straight line to data.")

    def run(self):
        while True:
            print("\n=== Machine Learning Tutor Agent ===")
            print("Choose a module:")
            print("1. Python Basics")
            print("2. Pandas Basics")
            print("3. Visualization")
            print("4. Linear Regression")
            print("5. Exit")

            choice = input("Enter your choice (1-5): ")

            if choice == "1":
                self.python_basics()
            elif choice == "2":
                self.pandas_basics()
            elif choice == "3":
                self.visualization()
            elif choice == "4":
                self.linear_regression()
            elif choice == "5":
                print("👋 Goodbye! Keep practicing your ML skills.")
                break
            else:
                print("❌ Invalid choice. Please try again.")
