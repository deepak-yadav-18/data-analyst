"""
To visualize the data :-
-------------------------
There are two ways to create charts in python :-
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
1. matplotlib :- Used to basic data visualization
2. seaborn :- used to visualize high level charts.
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
pip install matplotlib => in terminal

-----------------------------------------------------
matplotlib.pyplot => Used to plot 2-D => there are two axis -> X-axis and Y-axis

png => portable network graphics => images with no background attached
jpg => joint photographic group => images with attached background
svg => scalable vector graphics => zoomable images.

=> matplotlib is created by => John D. Hunter

Mathplotlib provides many built-in charts :
---------------------------------------------
=> line chart => plt.plot(x,y)
=> bar chart => plt.bar(x,y)
=> Scatter chart
=> Pie chart
=> Histogram chart
etc.
"""
import numpy as np
import matplotlib.pyplot as plt

# Data
# x = np.array([1, 2, 3, 4, 5])
# y = np.array([10, 20, 25, 30, 40])

# # Plot
# plt.plot(x, y, marker='H', color='r', label="Sales")

# # Labels
# plt.xlabel("Days")
# plt.ylabel("Revenue")
# plt.title("Sales Over Time")
# plt.legend()
# plt.grid(c="red")
# # Show plot
# plt.show()


# ========================= bar chart ======================
# Data
# categories = ["A", "B", "C", "D"]
# values = [40, 70, 30, 85]

# # Plot
# plt.bar(categories, values, color='pink')

# # Labels
# plt.xlabel("Category")
# plt.ylabel("Value")
# plt.title("Category Comparison")
# plt.grid()
# # Show plot
# plt.show()

# ========================== histogram chart ================================
# import numpy as np

# # Generate random data
# data = np.random.randn(1000)

# # Plot
# plt.hist(data, bins=13, color='purple', edgecolor='red')

# # Labels
# plt.xlabel("Value")
# plt.ylabel("Frequency")
# plt.title("Histogram of Random Data")

# # Show plot
# plt.show()

# =============================================================================

# import numpy as np
# import pandas as pd

# data = pd.read_excel(r"C:\Users\sagar\Desktop\Shresth , Manu and Tishu Data Analyst\pandas_module\house.xlsx")
# print(data.columns)

# area = data["Area"]
# price = data["Price"]

# plt.bar(area,price,width=20)

# plt.xlabel("Area")
# plt.ylabel("Price")
# plt.title("Area vs Price ")
# # Show plot
# plt.show()

# ============================== pie chart ==================================
# labels = ['Apple', 'Banana', 'Cherry', 'Dates']
# sizes = [30, 45, 15, 10]

# # Plot
# plt.pie(sizes, labels=labels, autopct='%1.2f%%', colors=['red', 'yellow', 'pink', 'brown'])

# # Title
# plt.title("Fruit Distribution")

# # Show plot
# plt.show()


# ==================================== Multiple Plots =====================================
categories = ["A", "B", "C", "D"]
values = [40, 70, 30, 85]


x = np.array([1, 2, 3, 4, 5])
y = np.array([10, 20, 25, 30, 40])


fig, axes = plt.subplots(1, 2, figsize=(10, 5))


# First subplot - Line plot
axes[0].plot(x, y, color='green')
axes[0].set_title("Line Plot")

# Second subplot - Bar plot
axes[1].bar(categories, values, color='red')
axes[1].set_title("Bar Chart")

# Show plots
plt.show()


