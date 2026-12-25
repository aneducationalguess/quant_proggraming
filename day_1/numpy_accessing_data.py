# accessing and changing specific rows/ columns

import numpy as np

a = np.array([[1,2,3,4,5],[6,7,8,9,10]])

print(a,a.shape)

print(a[1,3]) # to access a specific index also can use another method a[][] like cpp but is slower

print(a[0, :]) # to get a specifc row using the : sign 

print(a[: ,2]) # to get a specific column 

print(a[0, 1:4:2]) # fancier way to index star_index : end_index : step_size

a[0,1] = 67 # to change a specific index 

print(a)

a[: , 3] = [43,2] # to change a whole row also enter one element to keep the whole column same

print(a)

