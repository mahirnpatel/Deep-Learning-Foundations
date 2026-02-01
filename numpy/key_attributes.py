import numpy as np 
arr = np.array([[1,2,3],[4,5,6]])

print(arr.shape) #Returns the dimensions of array
print(arr.dtype) #Returns the data type 

print(arr.ndim) #Retrun the number of dimensions.


'''
Operations on Numpy arrays 
'''

#matrix multiplication 
a = np.array([[1,2], [3,4]])
b = np.array([[5,6], [7,8]])
print(np.dot(a,b))
