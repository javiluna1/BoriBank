# 0.Menu 
# 1.Registrar los usuarios. 
# 2.Login de los usuarios. 
# 3.Retirar dinero. 
# 4.Deposito de dinero.
# 5.Compras de brc.
# 6.Ver estado de cuenta.
# 7.Salir del programa.

from Usuarios import Usuario
from Base_De_Datos import DatosUsu

def mostrar_menu():
     return '''Bienvenido a BoriBank, Tu Banco de confianza.
      Por favor, elige una opción:
      1. Registrar usuario
      2. Iniciar sesión
      3. Retirar dinero
      4. Depositar dinero
      5. Comprar BRC
      6. Ver estado de cuenta
      7. Salir 
      \n Opcion: '''


while(True):
      opcion = 0
      opcion = int(input(mostrar_menu()))
      if opcion == 7 :
           resultado = input('''Estas seguro? SI O NO \n''')
           if resultado == 'Si'.lower():
                 break
      elif opcion == 1:
            persona1 = Usuario('0',"juan123", "@POPO")
            persona2 = Usuario("1", "Lucas89","LiLpOp@123")
            Base_De_Datos = DatosUsu()
            Base_De_Datos.guardarUsuario(persona2)
            
            
            
                  
            
            
             
      
      
      
    
    
    
    






