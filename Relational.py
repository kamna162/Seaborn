
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


#a)SCATTER PLOT- R
student_id = np.arange(1, 11)
marks = np.random.randint(50,100,10)
grades = np.random.choice(["A","B","C"], size=10)

data = pd.DataFrame({"Student_ID": student_id, "Marks": marks, "Grades": grades})

# sns.scatterplot(x="Student_ID", y="Marks", hue="Grades", style="Grades", s=100, data=data)
# plt.title("Scatter Plot Example")
# plt.show()

#B) LINE PLOT - R
# sns.lineplot(x="Student_ID", y="Marks", marker="o", linestyle="--", data=data)
# plt.title("Line Plot Example")
# plt.show()

#RELPLOT

#DISTRIBUTION SEABORN
#A) HISTOGRAM
# sns.histplot(data["Marks"], bins=5, kde=True, color="skyblue")
# plt.title("Histogram Example")
# plt.show()
 
# B)KDE PLOT
# sns.kdeplot(data["Marks"], fill=True, color="orange")
# plt.title("KDE Plot Example")
# plt.show()

#BOX PLOT
# sns.boxplot(y="Marks", data=data, palette="Set2")
# plt.title("Box Plot Example")
# plt.show()

# 3)CATEGORICAL PLOT
#a)BAR PLOT 
# sns.barplot(x="Grades", y="Marks", data=data, estimator=np.mean, ci=None, palette="Set1")
# plt.title("Bar Plot Example")
# plt.show()

#b)COUNT PLOT
# sns.countplot(x="Grades", data=data, palette="pastel")
# plt.title("Count Plot Example")
# plt.show()

#(c) Violin Plot
# sns.violinplot(x="Grades", y="Marks", data=data, palette="muted")
# plt.title("Violin Plot Example")
# plt.show()


#4️⃣ Matrix Plots
#a) HEATMAP
# matrix_data = np.random.rand(5,5)
# sns.heatmap(matrix_data, annot=True, cmap="coolwarm", linewidths=1)
# plt.title("Heatmap Example")
# plt.show()

#5️⃣ Multi-Plot Grids
# a)Pair Plot
sns.pairplot(data, hue="Grades", palette="Set2")
plt.show()

#(b) FacetGrid
# g = sns.FacetGrid(data, col="Grades", col_wrap=3)
# g.map(sns.histplot, "Marks", color="lightgreen")
# plt.show()
