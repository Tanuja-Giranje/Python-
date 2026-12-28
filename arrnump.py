import numpy as np

myarr=np.array([[3,4,5,6]])
print(myarr)
print(myarr.shape)
print(myarr[0,1])
print(myarr.dtype)
myarr[0,1]=34
print(myarr)


listarray=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(listarray)
print(listarray.shape)
print(listarray.size)

zeros=np.zeros((2,5))
print(zeros)

range=np.arange(15)
print(range)
