import numpy as np
"""
We have to create arrays :-
---------------------------
* np.array(list/tuple) :- Convert list Or tuple into Array
* np.arange(start,end+1,step+1) :- It creates an array assign values in a range
* np.zeros((row,column)) :- Create an array and fill all value 0
NOTE :- By default it stores 0s with float64 bit data type

* np.ones((row,column)) :- Create an array and fill with 1
NOTE :- By default it stores 1s with float64 bit data type

* np.full((row,column) , fillValue) :- create an array and fill all values by given value. 


Properties of an Array :
------------------------
^ data types :- arrayName.dtype
^ dimensions :- arrayName.ndim
^ shape :- array.shape ==> (row , column)
^ size :- arrayName.size
"""

arr = np.array([1,2,3,4,5,6,65,76,32,43,21,32],dtype=np.float32 )
# print(arr.dtype) # int64
# print(arr.ndim) # 1
# print(arr.shape) # (10,)
arr.shape = (6,2)
# print(arr)

arr2 = np.array([
                    ["Name","Age","Address"],
                    ["Ram",21,"Mathura"],
                    ["harish",26,"Mathura"],
                    ["Dinesh",24,"Mathura"],
                    ["ganesh",22,"Mathura"],
                    ["Rajendra",23,"Mathura"]])
# print(arr2)
# print(arr2.ndim) # 2
# print(arr2.shape) # (6, 3)
# print(arr2.size) # 18
"""
for i in arr2:
    for j in i:
        print(j,end="\t")
    print("\n-------------------------------")
"""

# ===========================================================================

#* fill array from 1-10
# arange_arr = np.arange(1,11)
#* fill array from 10-1 
arange_arr = np.arange(10,0,-1)

# arange_arr.shape = (2,5)

# print(arange_arr)

# ===========================================================================
zeros = np.zeros((10,10),dtype="int32")
# zeros[row][column] = value
zeros[0][0] = 10
zeros[5][4] = 10
# print(zeros)
# print(zeros.dtype)

# ===========================================================================

ones = np.ones((10,10),dtype=str)
# print(ones)

# ===========================================================================

empty = np.empty((2, 3))
# print(empty)

full = np.full((5,5), "No User" , dtype="U200")
# dtype = "Unumber" :- It allow every value can contain maximum given number of characters
# ex: :- dtype="U100" :- each value can contain Maximum 100 characters string value.
print(full.dtype)

# first row and dirst column
full[0][0] ="Ram singh"


# second row and third column
full[1][2] = "This is a Numpy Library"
print(full)
