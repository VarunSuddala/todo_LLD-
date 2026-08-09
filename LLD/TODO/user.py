memo = {}
import random
from task import Task
class User:
    def __init__(self,username,password):
        self.__username=username
        self.__password = password

    def login(self,password):
        return self.__password == password
    
class Customer(User):

    def __init__(self, username, password,name):
        super().__init__(username, password)
        self.cid= random.randint(1000,9999)
        self.name = name
        self.taskmanger = Task()

    def viewallTask(self):
        self.taskmanger.viewallTask()

    def addTask(self,name,description):
        return self.taskmanger.addTask(name,description)
                
    def updateTask(self,id,status):
        return self.taskmanger.updateTask(id,status)
    def deleteTask(self,id):
        return self.taskmanger.deleteTask(id)
    def viewTask(self,id):
        return self.taskmanger.viewTask(id)
def signup(username,password,name):

    if username in memo :
        print("username is already existed !")
        return
    memo[username] = Customer(username,password,name)

def signin(username ,password):
    if username not in memo:
        return False,False
    if memo[username].login(password):
        return True,memo[username]

