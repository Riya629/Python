import numpy as np
# Writing Txt file

# data=np.array([12, 23, 34, 45])
# np.savetxt("data.txt", data, fmt='%d', delimiter=",")
# print("data written sucessfully")

# Reading from the txt file

data=np.loadtxt("data.txt")
print(data)