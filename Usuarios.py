class Usuario:
    
   def __init__(self,id,username,password):
       self.username = username
       self.password = password
       self.id = id
       
   def ObtenerData(self):
        return {
            "id": self.id,
            "username": self.username,
            "password": self.password
        }
    
        
    
    