import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_excel("survey feedback analyzer.xlsx")
print("\n laod the data for survey feedback analyzer :\n",df)

#Average rating:
average_rating=df["rating"].mean()
print("average_rating:",round(average_rating,2))

#Percent of respondents who gave 4 or 5 
positive=df[df["rating"]>=4]
per=len("positive")/len(df) * 100
print("\n the percentage for respondent who gave 4 or 5 is :",round(per,2))

#rating by age
rating_age=df.groupby("age_group")["rating"].mean()
print("\n average rating by age group:")
print(rating_age)

#chart rating count
df["rating"].value_counts().sort_index().plot(kind="bar",title="Rating count ")
plt.show()

