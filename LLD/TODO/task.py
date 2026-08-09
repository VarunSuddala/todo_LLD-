class Task:
    def __init__(self):
        self.task = {}
        self.tasknum = 0

    def viewallTask(self):
            print(self.task)
    
    def addTask(self,name,description):
            self.tasknum+=1
            self.task[self.tasknum] = {"name" : name , "description" : description , "status":"incomplete"}
            
            
    def updateTask(self,id,status):
            self.task[id]["status"] = status
    def deleteTask(self,id):
            del self.task[id]
    def viewTask(self,id):
            print(self.task[id])