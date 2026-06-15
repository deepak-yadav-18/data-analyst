"""
syntax :-
--------
np.random.functionName()

================================
*np.random.random() :- generate random floating values in between 0 and 1
*np.random.randint(start , end) :- return random integer values from start to end-1 numbers
*np.random.rand(rowNumber , columnNumber) :- Generate an array of random floating values of given rows and columns.
*np.random.choice(arrayName,number) :- Pick n number of random value from an array.
*np.random.shuffle(arrayName) :- It change the order of values inside the array.
"""
import numpy as np
np.set_printoptions(precision=0)
random = np.random.random()
randint = np.random.randint(100,1000)
rand_arr = np.random.rand(10,5)*10
# print(random)
# print(randint)
# print(rand_arr)


arr = np.array((21,32,43,54,56,76,43,322))
choice = np.random.choice(arr,4)
np.random.shuffle(arr)
# print(arr)

# ^ arrayName.flatten() :- Used to flat an array, => convert multi-dimensional array to single dimensional array.
# ^ arrayName.transpose() :- Convert row into columns and columns into rows.
# ^ arrayName.T :- Convert row into columns and columns into rows.

arr2 = np.array([[1,2,3,4,5],[21,32,43,54,65]])

arr3 = arr2.flatten()

# arr4 = arr2.transpose()
arr4 = arr2.T
print(arr2)
print(arr4)