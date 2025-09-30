import numpy as np

arr= np.array([10,20,np.nan,30,np.nan,40])
cleared= np.nan_to_num(arr,nan=2)

print(cleared)