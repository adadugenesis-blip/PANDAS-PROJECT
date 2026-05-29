import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_excel("Sunday market sales analysis.xlsx")
print("\n laod the data for sunday market sales analysis :\n",df)

#Total Sales Revenue
total_revenue=df["total"].sum()
print("total revenue cost:",total_revenue)

#top selling item(quantity)
top_selling=df.groupby("item")["quantity"].sum().idxmax()
print("top selling item:",top_selling)

#Average price per item
average_price=df["price"].mean()
print("average_price:",average_price)

#chat
df.plot(kind="pie",title="sunday amarket sales chart")
plt.show()