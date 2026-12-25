# math capabilties of numpy 

import numpy as np


a = np.array([1,2,3,4])


a += 2

print(a)

a -= 4 

print(a)

#....... all other operations


# linear algebra


b = np.ones((2,3))


c = np.full((3,2),2)


print(np.matmul(b,c)) # multiplies the two matricies
