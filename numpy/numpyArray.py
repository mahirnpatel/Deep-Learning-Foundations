import numpy as np 

arr = np.array([1,2,3])
print("Simple numpy array : " , arr)

'''
Accessing the array index
->  To print a range of an array slciing is done.
'''

arr = np.array([[-1,2,0,4],
                [4, -0.5, 6, 0],
                [2.6, 0 ,7,8],
                [3,-7,4,2.0]])

arr2 = arr[:2, ::2] #First 2 rows and alternate columns ( 0 and 2)
print(arr2)


'''
In normal if you want to add 1 to the exisiting arrays element then you have to iterate and add 1 but in the numpy you dont have to do that much 
'''

a = np.array([[1,2],[3,4]])
print("A: " , a)

print("Adding 1 to every element :", a + 1)
print("Subtracting 1 to every element :", a -1)

'''
Adding two arrays
'''

b = np.array([[4,3],[2,3]])
print("Array sum : ", a + b )

'''
Reshaping and Flattening

-> Reshaping - Change the shape of an array while keeping the data same 

Flattening - Convert mutli dimensional arrays into one dimensional arrays 
'''

arr = np.array([2,3,3,4,5,6])
print("before reshaping : ", arr.shape)
reshaped_arr = arr.reshape(2,3)
print("After Reshapping : ", reshaped_arr.shape)
print("Print reshaped array",reshaped_arr)

flattened_arr = arr.flatten()
print("Before flattening the array : ", reshaped_arr.shape)
print(flattened_arr)
print("After flattening the array : ", flattened_arr.shape)
