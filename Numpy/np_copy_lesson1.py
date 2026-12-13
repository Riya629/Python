import numpy as np

original_data=np.array([1,2,3,4])
print("original_data",original_data)

print("\n")

copied_data=np.copy(original_data)
copied_data[0]=100
print("copied_data",copied_data)
