import pandas as pd
import matplotlib.pyplot as plt
df1=pd.read_excel("Super market sales snappshop.xlsx",parse_dates=["date"])
df1["month"]=df1["date"].dt.month
print("\n load the data for Super market sales snappshop :\n",df1)


#Revenue per store
revenue_per_store=df1.groupby("store")["revenue"].sum()
print("\n revenue per store:")
print(revenue_per_store)

#best selling product per unit 
best_selling=df1.groupby("product")["units_sold"].sum()
print("\n best selling product:")
print(best_selling)

# Month with highest spending 
hightest_spending=df1.loc[df1["month"].idxmax()]
print("\n highset spending month:")
print(hightest_spending)

#chart daily revenue trend  
df1.plot(x="date" ,y="revenue",kind="bar",title="daily revenue trend ")
plt.show()