from entities.user import User
from getpass import getpass

def registrar_user():
    name= input("nombre: ")
    account= input("Cuenta: ")
    if User.check_account_exists(account):
        print("Esa cuenta ya está en uso por otro usuario")
    else:
        curp= input("CURP: ")
        password= getpass("Contraseña: ")
        
        User.insert(name, account, curp, password)
        print("Se agrego correctamente ls cuenta")


    
def view_users():
    users=User.get_users()
    for user in users:
        print(f"ID: {user.id},NAME: {user.name}, CURP: {user.curp},account: {user.account} ")

def registrar_tarjeta():
    print("Registrar tarjeta")
    account= input("Cuenta: ")
    user= User.get_user_by_account(account)
    if user is None:
        print("Usuario no encontrado")
    else:
        tarjeta= input("Número de tarjeta: ")
        banco= input("Banco: ")
        tipo= input("Tipo de cuenta: ")
        User.insert_card(user.id, tarjeta, banco, tipo)
        print("Tarjeta registrada correctamente")
    
def login():
    account= input("Cuenta: ")
    password= getpass("Contraseña: ")
    user=User.get_user_by_account(account)
    if user and user.password == password: #conjunción 
        return True
    else:
        return False
    
    #return user and user.password == password # es lo mismo que lo anterior
    
#Si main es la puerta de entrada 
if __name__=="__main__": 
    print("Inicio de sesión ")
    if login():
        print(" Seleccione una opción del menú")
        print(" 1.-Registrar un usuario")
        print(" 2.-Consultar un usuario")
        print(" 3.-Agregar tarjeta")
        print(" 4.-Consultar tarjeta")
        option= int(input())
        if option ==1:
            registrar_user()
        elif option==2:
            view_users()
        elif option==3:
            registrar_tarjeta()
        elif option==4:
            view_cards() #falto hacerla :(     
    else:
        print("Usuario inválido")     
        
        
        #id_usuario numero de tarjeta, banco, cuenta 
        
        
        