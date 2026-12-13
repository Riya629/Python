import numpy as np
# #example of convertung data into  but we cannot convert a character into complex

# a=np.array([1,2,3], dtype=complex)
# print(a)

# #Now we are creating a structure numpy array

# x=np.array([(1,2.3),(3,4.5)], dtype=[("a","i4"),("b","f4")])
# print(x["b"])



# student=[("Riya", 20, 100), 
# ("ichya", 21, 99),
# ("sandy", 21, 45)]

# x=np.array(student, dtype=[("name", "U20"), ("age", int), ("marks", float)])
# print(x["name"])

#Example of np.assarray

a=[1,2]
x=np.array(a)
print(x)
 
print("\n")


y=np.asarray(a)
print(y)