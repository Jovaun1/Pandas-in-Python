import pandas as pd
import matplotlib.pyplot as plt


class EmployeeDataAnalyzer:
    def __init__(self, data):
        self.df = pd.DataFrame(data)

    def display_data(self):
        print("Displaying the DataFrame:")
        print(self.df)

    def describe_data(self):
        print("\nDescribing the DataFrame:")
        print(self.df.describe())

    def dataset_info(self):
        print(f"\nShape of the DataFrame: {self.df.shape}")
        print(f"Columns in the DataFrame: {self.df.columns.tolist()}")
        print(f"\nData Types:\n{self.df.dtypes}")

    def categorize_performance(self):
        def category(score):
            if score >= 8:
                return "High"
            elif score >= 5:
                return "Medium"
            else:
                return "Low"

        self.df["Performance Category"] = self.df["Performance"].apply(category)
        print("\nPerformance categories added.")
        print(self.df[["Name", "Performance", "Performance Category"]])

    def visualize_salary_distribution(self):
        plt.hist(self.df["Salary"], bins=5)
        plt.title("Salary Distribution")
        plt.xlabel("Salary")
        plt.ylabel("Frequency")
        plt.show()


# Sample Data
data = {
    "Name": ['Prince','Riya','Karan','Anjali','Rahul','Sita','Ravi','Amit'],
    "Age": [18,20,24,31,45,53,60,70],
    "Salary": [30000,20000,43000,40000,54000,60000,48000,58000],
    "Performance": [5,6,7,8,9,10,4,3]
}

if __name__ == "__main__":
    analyzer = EmployeeDataAnalyzer(data)
    analyzer.display_data()
    analyzer.describe_data()
    analyzer.dataset_info()
    analyzer.categorize_performance()
    analyzer.visualize_salary_distribution()