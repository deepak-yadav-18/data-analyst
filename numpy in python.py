"""
NumPy => Numerical Python developed By "Travis Oliphant" in 2005.
---------
We have to install numpy to use :-
----------------------------------
terminal/cmd => pip install numpy
check version :- pip show numpy

========================================================================
It Provides "array" datatype in python 

Python Data type :- int , float ,string,boolean , None , collectionData type(list,tuple,set,dictionary)
-------------------

Array :- these are used to store multiple values in a single variable.
--------

NOTE :- Python has no array data Type, because array work in python done by List.

Why we use numpy :-
--------------------
* Array is faster than list data type
* list is Hetrogenious(allow different data types) , Array is Homogenious (same data types)
* Many other python libraries are built-on numpy. Ex :- pandas , matplotlib and seaborn.
* list have limited functionality , Array have hundreads of functions
* array is multi-dimensional object.
* arrays are memory-efficient. 

"""
# Python is Object Oriented Programming Language.
# In Python everything is an object.


# Here we use numpy functionalities using np
import numpy as np

# Step1 :- We have to create an array.
# syntax:- arrayName = np.array(list/tuple)
lst = [10,20,30,50,60,70]
arr = np.array([[10,20,30,50,60,70.89],[10,20,30,50,60,70.89]],dtype="float16",ndmin=5)
print(lst)
print(type(arr)) # <class 'numpy.ndarray'> => number of dimensinal array

# print(arr.dtype)
print(arr)
print(arr.ndim)

"""
NumPy stores multi-dimensional data :-
--------------------------------------
1 dimension array => vector
2 dimension array => matrix
3 dimension array => tensor
n dimensions => ndarray.
"""

"""
bits 
byte => 8bits
kb => 1024bytes
mb => 1024kb
gb => 1024Mb

NumPy Data Types :-
--------------------
integer data types
int16 bits
int32
int64


Precision Order :- It follow in floating data
------------------
Precision Means how accurately a floating number is represented.

single precision order :- float32 bits
double precision order :- float64 bits
"""