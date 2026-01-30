import numpy as np

arr1 = np.full((64,28,3),8)
arr2 = np.full((64,28,3),5)

arr3 = np.stack([arr1,arr2],1)
print(arr3.shape)

arr1 = np.expand_dims(arr1,1)
arr2 = np.expand_dims(arr2,1)
result = np.concatenate((arr1,arr2),axis=1)

print(result.shape)

print(np.max(arr3-result))



w = np.full((2,2,3),1)
e = np.full((2,2,1),2)
print(w+e)
print(e)

A = np.array([[1,2],[3,4]])
B = np.array(5)
print(A)
print(B.shape)
