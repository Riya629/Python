# with simple without walrus operator
name=input("Enter name:")

if name:
    print(name)



    # with walrus operator


if name:=input("Enter name:"):
    print(name)


while(data:=input("Enter somethings..")) != "quit" :
    print(data)