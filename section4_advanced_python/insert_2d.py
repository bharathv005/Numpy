import numpy as np
arr_2d=np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])
arr_2d=np.insert(arr_2d,3,[10,11,12],axis=0)
print(arr_2d)