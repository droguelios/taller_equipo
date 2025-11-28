import csv
import os 
def usuarios_predeterminado(archivo):
    usuarios= cargar_usuarios(archivo)
    usuarios_predeterminado=[{
        { "usuario":"bombocla", "contraseña": "roropiroro1234"},
          { "usuario":"tumama24", "contraseña": "holo1234"} }]
    for u in usuarios_predeterminado:
        if not any (x["usuario"] == u["usuario"] for x in usuarios):
            usuarios.append(u)
    guardar_datos(archivo,usuarios)
    
def guardar_datos_append(usuario,guardar):
    empty_file= not os.path.exists(usuario) or os.path.getsize(usuario) == 0
    with open(guardar, "a", newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["usuario","contraseña"]) 
        if empty_file:
            writer.writerow(["usuario","contraseña"]) 
            print("se guardaron l<os usuarios")

def guardar_datos(usuario,guardar):
    with open (usuario, "w" , newline="") as f:
        writer= csv.writer(f)
        writer.writerow(["usuario","contraseña"])
        for u in guardar:
            writer.writerow([u["usuario"], u["contraseña"] ])
    print(f"se guardo en {usuario}")

def cargar_usuarios(archivo):
    usuarios=[] 
    if os.path.exists(archivo) and os.path.getsize(archivo)>0:
        with open (archivo,"r") as f:
            reader=csv.DictReader(f)
            usuarios=list(reader)
    return usuarios

def usuario_exixte(nombre_usuario,usuarios):
    return any(u["usuario"] == usuarios for u in usuarios)

def validar_usuario(nombre_usuario):
    if len(nombre_usuario)<3:
        return False
    if "" in nombre_usuario:
        return False , "el usuario no puede contener espacios" 
    return True, ""

def validar_contraseña(contraseña):
    if len (contraseña) < 6:
        return False,"la contraseña debe tener al emnos 6 letras o numeros"
    return True, ""

def pedir_usuario_valido(usuarios):
    while True:
        user= input("usuario: ").strip()
        if len(user) < 3 :
            print("minimo 4 letras")
        elif "" in user:
            print("sin espacios")
        elif usuario_exixte(user, usuarios):
            print(f"{usuario_exixte} este ya existe")
        else:
            return user
def validar(user, pwd, usuarios):
    if len(user) <3:
        return False ,"usuario muy corto"
    if "" in user:
        return False, "usuario muy corto"
    if usuario_exixte(user,usuarios):
        return False,"usuario ya existe"
    if len (pwd) < 6:
        return False,"la contraseña es muy corta"
    return True , "okey"
def registrar_usuarios(archivo):
    usuarios=cargar_usuarios(archivo)

    while True:
        print("registrar usuarios")
        user_name=input ("usuario: ").strip
        if user_name.lower()== "salir":
            break
        contraseña=input("contraseña: ").strip()
        valido, msg = validar({"usuario":user_name,"contraseña": contraseña })
        if not valido:
            print(f"{msg}")
            continue
        usuarios.append({"usuario": user_name,"contraseña":contraseña})
        guardar_datos(archivo,usuarios)
        print(f"usuario {user_name} registrado")





