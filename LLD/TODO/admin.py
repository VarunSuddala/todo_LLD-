from user import User

from user import memo

class admin(User):
    def __init__(self, username, password):
        super().__init__(username, password)
        self.adminid = 000

    def viewalluser():
        print(memo)

    def deleteuser(username):
        del memo[username]

    def edituser(username,edit:dict):
        curr = memo.get(username)
        curr = edit
        memo[username]  = curr

    
