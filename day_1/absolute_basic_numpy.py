import numpy as np

# creating a new nparray and demonstratin the built in fuctions of the array

a = np.array([1,2,3,4]) # uses a list also this is 1d array also additional arguments like dtype = 'int16' can also be used

b = np.array([[1,2,3,4],[5,6,7,8]]) # this is a 2d array


print(a)  # out : [1,2,3,4]

print(b) # out: [[1,2,3,4]
         #      [5,6,7,8]]
print(a.ndim) # gives the dimension of the array here 1 

print(b.ndim) # here 2

print(a.shape) # showcases the shape of the array as a vectors basically specifies the lenght of each dimension


print(b.shape) 

print(a.dtype) # gives the data type


print(a.itemsize) # gives the size of each element in the array

print(a.nbytes) # gives the total size of the entire array