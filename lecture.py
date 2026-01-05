import seaborn as sns
import numpy as np 
import pandas as Pd
import matplotlib.pyplot as plt
# print(sns.get_dataset_names())
  
  # FOR PRINTING STARTING DATA
penguins=sns.load_dataset("penguins")
print(penguins.head())

 # COUNTS NO. OF ELEMENT
# print(penguins["species"].value_counts())
# print(penguins["island"].value_counts())

#GRAPH BETWEEN TWO NUMERICAL DATA

# sns.set_style("ticks")# use for styling background
# sns.set_context("notebook")# size of line and text or graph visibility
# sns.scatterplot(data=penguins,x="flipper_length_mm",y="body_mass_g",hue="island",palette="coolwarm")
# sns.despine()#use for remove the top and right lines(spines),if needed set parameter also like left/right=true  to remove that as well
# plt.show()

#GRAPH BETWEEN ONE NUMERICAL AND ONE CATEGORICAL DATA
# sns.scatterplot(data= penguins,x="species",y="body_mass_g",hue="island",style="sex")#not clearly understandable so..
# plt.show()
                 
                 #or

# sns.set_context("talk")
# sns.swarmplot(data= penguins,x="species",y="body_mass_g",hue="island")#so...we use this or stripplot
# sns.despine()
# plt.show()

# USE ONLY WHEN WE NEED TO VISUALIZE ONLY ONE FEATURE

# sns.histplot(data=penguins,x="body_mass_g",hue="sex")
# plt.show()

# REGRESSION PLOT
sns.regplot(data=penguins,x="body_mass_g",y="flipper_length_mm")
plt.show()