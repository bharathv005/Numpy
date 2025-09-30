import numpy as np
arr_1d=np.array([1,2,3])
arr_2d=np.array([4,5,6])
arr_concat=np.concatenate((arr_1d,arr_2d),axis=0)
print(arr_concat)