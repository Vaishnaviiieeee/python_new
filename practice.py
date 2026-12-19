
lst = [1, 2, 3, 4, 5]
print(lst)

import numpy as np
# 1D ARRAY
print("\nThis is 1D array")
a = np.array([1, 2, 3, 4, 5,])
print(a)
print(type(a))
print(a.size)
print(a.shape)
print(a.dtype)

# 2D ARRAY
print("\nThis is 2D array")
b = np.array ([[1, 2, 3.4, 4, 5],
      [6, 7, 8, 9, 10]])
print(b)
print(type(b))
print(b.size)
print(b.size)
print(b.shape)
print(b.dtype)


# 3D ARRAY
print("\nThis is 3D array")
c = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])
print(c)
print(type(a))
print(c.size)
print(c.shape)
print(c.dtype)
print(c.transpose())

