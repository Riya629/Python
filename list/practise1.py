# students=[]
# num=int(input("Enter how many students?"))
# for i in range(num):
#     name=input("Enter name")
#     age=int(input("Enter age"))
#     students.append([name, age])
# # print(f"{students[0]}\t {students[1]}\t")
# print(students)

#dcitioanry example
# students=[]
# num=int(input("Enter how many students"))
# for i in range(num):
#     name=input("Enter name")
#     age=int(input("Enter age"))
#     students.append(
#         {
#             "name":name,
#             "age":age
#         }
#     )

# print(f"{students[0]}\t {students[1]}")



# students=[]
# with open("students8.txt","w") as file:
#     for i in range(2):
#         name=input("Enter name:")
#         address=input("Enter address:")
#         contact=input("Enter contact")
#         students.append([name, address, contact])
#         file.write(f"{name}, {address}, {contact}\n")



with open("students8.txt","r") as file:
    data=file.read()
    print(data)