"""
Using pandas we can read and write different format files :-
------------------------------------------------------------
=> csv files
=> excel files
=> json files
=> html files
=> sql files

syntax: to read data
-------
pd.read_csv("fileName.extension") => to read csv file
pd.read_excel("fileName.extension") => to read excel file
pd.read_json("fileName.extension") => to read json file
pd.read_html("fileName.extension") => to read html file
pd.read_sql("fileName.extension") => to read sql file

=> These functions returns dataFrames (2-dimensional).

syntax: to write data
-------

pd.to_csv("fileName.extension") => to write csv file
pd.to_excel("fileName.extension") => to write excel file
pd.to_json("fileName.extension") => to write json file
pd.to_html("fileName.extension") => to write html file
pd.to_sql("fileName.extension") => to write sql file
"""
import pandas as pd

csv = pd.read_csv(r"C:\Users\sagar\Desktop\Shresth , Manu and Tishu Data Analyst\pandas_module\assignment.csv") 
# print(csv)

# print("\nsize of the Data: ",csv.size)
# print("\nShape of data : ",csv.shape)
# print("\nSummary of the data : \n",csv.describe())
# print("\nTotal Records : ",csv.count())
# print("\nInformation : ",csv.info())

# print(csv.head()) #^ By default it returns top 5 rows records
# print(csv.head(100)) 

"""
.sum()
.mean()
.median()
.std()
.var()
.info()
.describe()

"""
employees = pd.DataFrame({
    "EmployeeID": range(1001, 1021),
    "Name": [
        "Aarav", "Priya", "Rahul", "Sneha", "Vikram",
        "Ananya", "Karan", "Meera", "Rohan", "Pooja",
        "Arjun", "Neha", "Yash", "Simran", "Aditya",
        "Kavya", "Manish", "Isha", "Dev", "Ritika"
    ],
    "Department": [
        "HR", "IT", "Finance", "IT", "Sales",
        "HR", "Finance", "Sales", "IT", "Marketing",
        "Marketing", "HR", "Finance", "Sales", "IT",
        "Marketing", "HR", "Finance", "Sales", "IT"
    ],
    "Age": [
        25, 30, 28, 26, 35,
        29, 31, 27, 32, 24,
        33, 28, 36, 29, 27,
        31, 34, 26, 30, 25
    ],
    "Salary": [
        40000, 70000, 65000, 72000, 55000,
        45000, 68000, 52000, 75000, 48000,
        50000, 43000, 80000, 60000, 71000,
        53000, 47000, 66000, 58000, 73000
    ],
    "Experience": [
        2, 6, 5, 4, 10,
        3, 7, 4, 8, 2,
        9, 3, 12, 5, 6,
        7, 8, 4, 6, 5
    ]
})
# print("records inserted..")


# print(employees.head())

"""
df.groupby("group_columnName")["columnName"].function()
"""

salary_group = employees.groupby("Department")["Salary"]
# print(salary_group) # <pandas.api.typing.SeriesGroupBy object at 0x000001EEE3E174D0>

salary_group = employees.groupby("Department")["Salary"].sum()
# print(salary_group)

salary_group_average = employees.groupby("Department")["Salary"].mean()
# print(salary_group_average)

salary_group_statics = employees.groupby("Department")["Salary"].agg(["sum","mean","std"])
salary_group_statics = employees.groupby(["Department","Name"])["Salary"].agg(["sum","mean","std"])
# print(salary_group_statics)
# ==========================================================================================

# print(employees.describe())
# print(employees.info())

def column_count(column_Name):
    count=0
    for i in employees["Department"]:
        if(i==column_Name):
            count+=1
        
    print(f"Total number of columns of {column_Name} is : {count}\nIndex: {i.index(column_Name)} ")

# column_count("IT")
# column_count("HR")
# column_count("Marketing")

#* ======================== get value by its index number ===============================
# dataFrameName.iloc["columnName"]

# print(employees.head())
# print()
# print(employees.iloc[2])
# print(employees.loc[1,"Salary"])

#* ======================================== pivot_table in pandas ======================
# pd.pivot_table()

pv_table = pd.pivot_table(employees,values="Salary",index="Department",aggfunc=["sum","count","max","min","mean","var"])
# print(pv_table)

#* ============================ sorting in dataframe ===================================
# df.sort_value() :- Used to sort a column on the basis of their values.

salary_sorting = employees.sort_values("Salary")
Experience_sorting = employees.sort_values("Experience")
# print(Experience_sorting)
#* ======================================================================================
n_small = employees.nsmallest(5,"Salary") # return N number of smallest values from dataframe.
n_largest = employees.nlargest(10,"Salary") # return N number of largest values from dataframe.

# print(n_small)
# print(n_largest)

#* =============================== custom validation ==========================================
# .apply(lambda)
# .map(lambda)

# print(employees["Salary"])
# apply_salary = employees["Salary"].apply(lambda x:x+10)
apply_salary = employees["Salary"].map(lambda x:x+10)
# print("\nAfter Custom apply function :- \n")
# print(apply_salary)

#* ================================= filter records ===========================================
# df.where(condition)

above_50_salary_df = employees.where(employees["Salary"]>50000)
# print(above_50_salary_df)
#* .isnull() :- return true if particular column value is null 
# print(above_50_salary_df.isnull())
#* .fillna(value) :- used to fill num values in a dataFrame.
# new_df = above_50_salary_df.fillna(0)
# print(new_df)
#* .dropna() :- Used to remove null values from dataFrame.
drop_na_df =above_50_salary_df.dropna()
# print(drop_na_df)

df2 = employees["Salary"]>50000 # return a table which return True or False for those columns which satpisfied conditions.
# print(df2)


#* =============================== merging two dataFrames ======================================
#* df1.merge(df2,on="commonColumnName",where="inner/left/right")
# DataFrame 1: Customer information
df_customers = pd.DataFrame({
    "customer_id": [101, 102, 103, 104],
    "name": ["Alice", "Bob", "Charlie", "Diana"],
    "city": ["New York", "Chicago", "Boston", "Seattle"]
})

# DataFrame 2: Order information
df_orders = pd.DataFrame({
    "customer_id": [101, 102, 102, 104, 105],
    "order_id": [1001, 1002, 1003, 1004, 1005],
    "amount": [250, 180, 320, 150, 400]
})
# print("Customers:")
# print(df_customers)

# print("\nOrders:")
# print(df_orders)


new_df = df_customers.merge(df_orders,on="customer_id")
# print(new_df)
#*  ==================================== string functions =========================================
# print(df_customers["name"].str.upper())
"""
df["col"].str.lower()
df["col"].str.upper()
df["col"].str.contains()
df["col"].str.replace()
df["col"].str.split()
"""
#* ========================================= date and time =======================================
#* date = pd.to_datetime("month-date-year")
date = pd.to_datetime("06-01-2026")
# print(date)
# print(date.month)
# print(date.day)
# print(date.year)

# ===============================================================================================
# To work with excel sheets we have to use openpyxl module.
# openpyxl => the engine required to process modern Excel formats


excel_sheet = pd.read_excel(r"pandas_module\house.xlsx", engine='openpyxl')
# print(excel_sheet.head())

