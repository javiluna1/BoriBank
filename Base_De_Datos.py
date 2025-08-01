import json
import os 

class DatosUsu:
    
    
    def __init__(self):
        pass
 
    def guardarUsuario(self,usuario):
        
        # Obtener usuarios existente de la lista
        usuarios = []
        if os.path.exists("usuarios.json"):
            with open("usuarios.json", "r") as archivo:
                usuarios = json.load(archivo)
                
        # Añadir nuevo usuario
        usuarios.append(usuario.ObtenerData())
        
                
        # Convertir a JSON y guardar en archivo
        with open("usuarios.json", "w") as archivo:
            json.dump(usuarios, archivo, indent=4)