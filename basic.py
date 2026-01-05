import seaborn as sns
import matplotlib.pyplot as plt


# load sample dataset
data = sns.load_dataset("tips")

# simple plot
sns.scatterplot(x="total_bill", y="tip", data=data)

plt.title("Seaborn Test Plot")
plt.show()
