from user import signin,signup
if __name__=="__main__":

    while True:
        print("1 : login")
        print("2 : register")
        op1=int(input("enter the option 1 or 2 :  ")) 
        if op1==1:
            username=input("enter your username : ")
            password = input("enter your password : ")
            ok,obj = signin(username,password)
            if not ok :
                print("invalid details !")
                continue
            while True:
                print("welcome to your dashboard !")
                print("your username is : ",obj.name)
                print("0: view all task")
                print("1:add task")
                print("2:view task")
                print("3:update task")
                print("4:delete task ")
                print("5:logout")
                op2=int(input("enter option from above ! "))
                if op2==0:
                    obj.viewallTask()
                elif op2==1:
                    task = input("enter task name : ")
                    dis = input("enter dis")
                    obj.addTask(task,dis)
                elif op2 == 2:
                    id = int(input("enter taskid : "))
                    obj.viewTask(id)
                elif op2 == 3:
                    id=int(input("enter taskid : "))
                    status = input("enter status [completed/not completed] : ")
                    obj.updateTask(id,status)
                    if status == "completed":
                        print("task completed !")
                        obj.deleteTask(id)
                elif op2 == 4:
                    id=int(input("enter taskid : "))
                    obj.viewTask(id)
                    ans = input("are you sure you want to delete this task ? [y/n] : ")
                    if ans == "y":
                        obj.deleteTask(id)

                elif op2 == 5:
                    break
                else:
                    print("invalid option !")

        elif op1==2:
            username=input("enter your username : ")
            password = input("enter your password : ")
            name = input("enter your name : ")
            signup(username,password,name)
