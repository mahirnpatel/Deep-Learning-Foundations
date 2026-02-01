import numpy as np 

x = np.array([1,2])
print(x.dtype)


x = np.array([1.2,2.5])
print(x.dtype)

# Forced Datatype
x = np.array([1,2], dtype=np.int64)
print(x.dtype)
