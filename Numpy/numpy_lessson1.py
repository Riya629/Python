import numpy as np

# we are practising some numpy functions
# EXAMPLE OF ONE DIMENSIONAL ARRAY
ad1 = np.array([1, 2, 3])
print(ad1)

print("\n")

print(type(ad1))
print(ad1.shape)
print(ad1.size)

print("\n")

# EXAMPLE OF 2D ARRAY

ad2 = np.array([[1, 2, 3], [1, 2, 3]], dtype=np.float32)
print(ad2)
print(type(ad2))
print(ad2.shape)
print(ad2.size)


# EXAMPLE OF 2D AARAY

ad3 = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(ad3)
print(type(ad3))
print(ad3.shape)

# we can change the dataype in this way too
print(ad1.astype(np.float32))

# STRUCTURE ARRAY IN NUMPY
records = [("Aman", "20", 99), ("Riya", 21, 98), ("sandy", 20, 78)]
data = np.array(records, dtype=[("name", "U20"), ("age", int), ("marks", float)])
# No, this is not the correct structured dtype definition.
# Why? Because NumPy needs two things for each field:
# 1. What is the field called?
# 2. What type of data will it store?
# # Just giving names does not tell NumPy how to store the values.
print(data["name"])
print(data["age"])

het = np.array(["riya", 2, 3, 2.2, True])
print(het)  # all will be printed in string form

# Don't convert all my values into one common type. Store each value as its own Python object.
het = np.array(
    ["riya", 2, 3, 2.2, True], dtype=object
)  # this will not return all in string form
print(het)
