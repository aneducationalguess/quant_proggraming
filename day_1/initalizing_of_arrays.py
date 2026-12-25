# initialization of different arrays in numpy

import numpy as np

a = np.zeros((5,7))  # initalizes an arrays with zeroes takes in the shape 

print(a)

b = np.ones((2,5)) # same but with ones

print(b)

c = np.full((2,5), 67) # for any other number first parameter is shape followed by the fill number

rand = np.random.rand(1,3) # to create a random array of decimals also it uses a direct shapes rather than tuples to use them use rand_sample()

print(rand)

rand_int = np.random.randint(50, size = (2,3)) # gives a random arrays of said shape within said range

print(rand_int)


identity_matrix = np.identity(6) # gives and identity matrix p.s. idk what that is...

print(identity_matrix)

reap = np.reapeat(rand_int, 3) # to repeat a said array

print(reap)
