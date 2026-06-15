"""
================================== pandas ========================================
=> It is used to represents data in tabular format.

It is developed By "Wes McKinney" in 2009.

^Key Reasons to Use Pandas
* => Easy Data Loading: Reads and writes data from Excel, CSV, SQL databases, JSON, and HTML.
* => Handles Messy Data: Offers built-in tools to find, fill, or drop missing and corrupted values.
* => Powerful Cleaning: Filters rows, drops columns, renames labels, and converts data types instantly.
* => Smart Data Alignment: Automatically aligns data during operations, preventing mismatch errors.
* => Flexible Reshaping: Pivots, melts, merges, and joins multiple datasets together easily.
* => Time-Series Support: Excels at handling dates, time zones, and moving-window statistics.
* => High Performance: Built on top of NumPy, making it highly optimized for large datasets.


& => We have to install pandas :- pip install pandas
& => check pandas  :- pip show pandas
============================ Pandas DataStructures ===============================
In pandas there are teo types of data structures :
--------------------------------------------------
1. series :- Data is arranged in 1-dimensional array format.
pd.Series(array)
2. dataFrame :- Data is represented by 2-dimensional (row and column format) structure.
pd.DataFrame(dictionary)
"""
import pandas as pd

# series = pd.Series([10,20,30,40,50,60],index=["a","b","c","d","e","f"])
# print(series)

data = {
    "Name":["ram","karan","yogesh"],
    "Age" :[21,32,43],
    "Address" : ["Mathura","Raya","Gokul"],
    "Marks":[76,87,98]
}

df = pd.DataFrame(data)
print(df)
# print("Sum of all Marks : ",df["Marks"].mean())
print(df.shape)
print(df.size)
print(df.describe())
print()
print(df.info())