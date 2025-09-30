import numpy as np

arr= np.array([10,-np.inf,20,30,np.inf,40])
cleared= np.nan_to_num(arr,posinf=2)
print(np.isinf(arr),cleared)