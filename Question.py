
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
data = sns.load_dataset("tips")

sns.set_theme()
print(data)
g = sns.relplot(
    data=data,
    x="total_bill",
    y="tip",
    row="time",
    col="smoker",
    kind="line"
)

plt.show()



