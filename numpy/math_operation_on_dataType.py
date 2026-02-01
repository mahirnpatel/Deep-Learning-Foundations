import numpy as np

arr1 = np.array([[4,7], [2,6]], dtype = np.float64)

arr2 = np.array([[3,6],[2,8]], dtype= np.float64)

#Addition 
print("Addition : ", arr1 + arr2)
print("Addition : ", np.add(arr1, arr2))

#Subtraction 
print("Subtraction : ", arr1 - arr2)
print("Subtraction : ", np.subtract(arr1, arr2))

#Square root of Array
print("Square root of all elements : " , np.sqrt(arr1))

#Transpose of array 
print("Transpose : ", arr1.T)
