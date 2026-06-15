"""
Mathematics operators  :- + , - , * , / 
Aggregated Functions
Random Module Functions
"""
import numpy as np

# This function is used to set floating points in numpy array
np.set_printoptions(precision=2)


arr1 = np.array([ 10 , 2 , 33 , 4 , 5 , 6 , 7 , 8 , 90 ,120])
arr2 = np.array([ 10 , 12 , 8 , 24 , 35 , 6 , 77 , 18 , 9 ,10])
# print(arr1)
"""
print(arr1+arr2)
print(arr1-arr2)
print(arr1*arr2)
divide = arr1/arr2
print(divide)
print(arr2%arr1)
"""

# np.add(arr1,arr2)
# np.subtract()
# np.multiply()
# np.divide()
# np.mod()

# ====================== Aggregated Functions ===========================
arr = np.array([21,3,2,43,54,65,76,87,9,43,np.nan])
#* To find the sum of all values => np.sum(array)
sum = np.sum(arr)
# print(sum)

#* To find the product of all values => np.prod(array)
product = np.prod(arr)
# print(product)

#* To find the mean of all values => np.mean(array)
# print(np.mean(arr))
# print(np.median(arr))
# print(np.average(arr))

# These functions are used when there is any nan(not a number) value in array.
# print(np.nansum(arr))
# print(np.nanmean(arr))
# print(np.nanmedian(arr))

ar = np.array((1,2,3,4,5))
#^ print(np.cumulative_sum(ar)) #  [ 1  3  6 10 15]
# print(np.prod(ar))
#^ print(np.cumulative_prod(ar)) # [  1   2   6  24 120]

def cuml_sum(ar):
    cumulative_sum = []
    count=0
    while(count<len(ar)):
        sum=0
        product = 1
        for i in range(count+1):
            sum = sum+ar[i]
            product = product*ar[i]
        count+=1
        cumulative_sum.append(sum)


    print(np.array(cumulative_sum))


def cuml_prod(ar):
    cumulative_prod = [] 
    count=0
    while(count<len(ar)):
        sum=0
        product = 1
        for i in range(count+1):
            sum = sum+ar[i]
            product = product*ar[i]
        count+=1
        cumulative_prod.append(product)

    print(np.array(cumulative_prod))

# array1 = np.array((10,20,30,40))
# cuml_sum(array1)

#* np.std() :- This function is used to find the standard deviation of an array
#* np.var() :- This function is used to find variance in array



arr = np.array([12,3,2,43,54,65,32,21])
score1 = np.array((49, 50, 51))
score2 = np.array((10, 50, 90))
mean = np.mean(score2)
standard_deviation = np.std(score2)
variance = np.var(score2)

print("Mean is : ",mean)    
print("Standard Deviation is : ",round(standard_deviation,1))
print("Variation is : ",round(variance,1))

"""
standard deviation :-
---------------------
Standard deviation is a measure of how spread out numbers are in a data set.
*A small standard deviation means the values are close to the average (mean).
*A large standard deviation means the values are more spread out.

 σ  =sqrt(∑((xi​−μ)2​)/N)   
​

mean-value

=> (50-10)**2 + (50-50)**2 + (50-90)**2
=> 1600 + 0 + 1600 => 3200

std = (3200/3)**0.5 => 1066.66

"""

# print(round((3200/3)**.5 , 1))
print(32.7**2)



