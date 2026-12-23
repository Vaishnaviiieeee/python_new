
# lst = [1, 2, 3, 4, 5]
# print(lst)

import numpy as np
# # 1D ARRAY
# print("\nThis is 1D array")
# a = np.array([1, 2, 3, 4, 5,])
# print(a)
# print(type(a))
# print(a.size)
# print(a.shape)
# print(a.dtype)

# # 2D ARRAY
# print("\nThis is 2D array")
# b = np.array ([[1, 2, 3.4, 4, 5],
#       [6, 7, 8, 9, 10]])
# print(b)
# print(type(b))
# print(b.size)
# print(b.size)
# print(b.shape)
# print(b.dtype)


# # 3D ARRAY
# print("\nThis is 3D array")
# c = np.array([[1, 2, 3],
#               [4, 5, 6],
#               [7, 8, 9]])
# print(c)
# print(type(a))
# print(c.size)
# print(c.shape)
# print(c.dtype)
# print(c.transpose())

# a = np.empty((6,3), dtype=float)
# print(a)

# b = np.once[6]
# print(b)

# a = np.array([1,2,3,4])
# print(a)
# print(a[0:])
# print(a[1:3])
# print(a[0:-3])
# print(a[::2])
# print(a.dtype)

b = np.array([[1, 2, 3],
             [4, 5, 6],
             [7, 8, 9]])
# print(b)
# print(b.shape)
# print(b.ndim)
# print(b.size)
# print(b[1])
# print(b[1][2])
# print(b[:,:2])
# print(b[:,:3])
# print(b[:2,:2])
# b[1] = ([10,10,10])
# b[2]=99
# print(b)

# print(b.sum())

# a = np.array ([1,2,3,4])
# print(a.sum())
# print(a.mean())
# print(a.std())
# print(a.var())

# Summary statistics
# b = np.array([[1,2,3],
#               [4,5,6],
#               [7,8,9]])
# print(b.sum())
# print(b.mean())
# print(b.std())
# print(b.var())
# print(b.sum(axis=0))
# print(b.sum(axis=1))
# print(b.mean(axis=0))
# print(b.mean(axis=1))
# print(b.std(axis=0))
# print(b.std(axis=1))
# print(b.var(axis=0))
# print(b.var(axis=1))

# Boardcasting and vectorized operations
a = np.arange(4)
# print(a)
# print(a+10)
# print(a*10)
# print(a)
# print(a+=100)

# l=[10,20,30,40]
# print(l)
# for i in l:
#     l=i*10
# print(l)     
# print([i*10 for i in l])

# a = np.arange(4)
# b= np.array([10,10,20,20])
# print(a+b)
# print(a*b)

#   Boolean arrays
# a = np.arange(4)
# print(a)
# print(a[[0,-1]])
# print(a[[0],[-1])
# print(a[[True,False,False,True]])
# print(a[a>=2])
# print(a>=2)
# print(a[a>=2])
# print(a.mean())
# print(a[a>a.mean()])
# print(a[~(a>a.mean())])
# print(a[(a==0) | (a==1)])
# print(a[(a<=2) & (a%2==0)])


c = np.random.randint(100, size=(3,3))
print(c)
# print(c[np.array([
#     [True, False, True],
#     [False, True, False],
#     [True, False, True]
# ])])
print(c>30)
print(c[c>30])