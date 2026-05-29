import pandas as pd
import matplotlib.pyplot as plt
df1=pd.read_excel("Month expense tracker.xlsx",parse_dates=["date"])
df1["month"]=df1["date"].dt.month
print("\n load the data for Month expense tracker:\n",df1["category"].value_counts())

#Total spent per month 
total_spent=df1.groupby("month")["amount"].sum()
print("\n total spent per month:")
print(total_spent)

#Total spent per category 
total_category=df1.groupby("category")["amount"].sum()
print("\n total spent per category:",total_category)

#Month with highest spending 
top_month_spending= total_spent.idxmax()
print(top_month_spending)

#a chart spending by category 
df1.plot(x="category" ,y="amount",kind="bar",title="spending by category")
plt.show()