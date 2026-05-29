import pandas as pd
import matplotlib.pyplot as plt
df1=pd.read_excel("class grades explore.xlsx")
print("\n load the data for class grades explore:\n",df1)

#Average score per subject
average_scores=df1.groupby("subject")["score"].mean()
print("\n average score per subject:")
print(average_scores)

#top scoring overall student 
top_student=df1.loc[df1["score"].idxmax()]
print(top_student["score"])

#number of students with score above 80
above_80=len(df1[df1["score"]>80])
print(above_80)

#chat for score
df1.plot(kind="bar",title="score distribution")
plt.show()