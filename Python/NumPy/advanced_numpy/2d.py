import numpy as np

arr_2d = np.array([[12,13],[16,17]])
print(arr_2d)

new_arr = np.insert(arr_2d, 1,[14,15],axis=1)
print(new_arr)