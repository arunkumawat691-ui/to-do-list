task = [ ]

while  True:
    print("1. Add New element ")
    print("2. Add delete ")
    print("3. Add display ")
    print("4. Add exit ")
    cas =int(input("enter what you want to do"))

    if cas == 1:
        add = input("what task do you want add ")
        task.append(add)
        
    elif cas==2:
        de = input("what task do you want delete ")
        if de in task:
            task.remove(de)
        else :
            print("not found try again")
        
    elif cas == 3:
        for index, value in enumerate(task, start=1):
            print(index, value)

    elif cas == 4:
        print("exit form project")
        break
    else:
        print("worng input")
    

