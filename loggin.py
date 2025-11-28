import csv
import os

# ===================== CRUD EQUIPOS ======================

def guardar_equipos(ruta, equipos):
    with open(ruta, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["equipo"])
        for e in equipos:
            writer.writerow([e["equipo"]])

def cargar_equipos(ruta):
    equipos = []
    if not os.path.exists(ruta):
        return equipos
    with open(ruta, "r") as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            equipos.append({"equipo": row[0]})
    return equipos

def agregar_equipo(equipos):
    equipo = input("nombre del equipo: ").lower().strip()
    if any(c.isdigit() for c in equipo):
        print("solo letras")
        return
    equipos.append({"equipo": equipo})
    guardar_equipos("equipos.csv", equipos)
    print("equipo guardado")

def ver_equipos(equipos):
    if not equipos:
        print("no hay equipos")
        return
    print("\n=== EQUIPOS ===")
    for e in equipos:
        print(e["equipo"])

def actualizar_equipo(equipos):
    nombre = input("equipo a actualizar: ").lower().strip()
    for e in equipos:
        if e["equipo"] == nombre:
            nuevo = input("nuevo nombre: ").lower().strip()
            if nuevo:
                e["equipo"] = nuevo
                guardar_equipos("equipos.csv", equipos)
                print("equipo actualizado")
            return
    print("no encontrado")

def eliminar_equipo(equipos):
    nombre = input("equipo a borrar: ").lower().strip()
    for e in equipos:
        if e["equipo"] == nombre:
            equipos.remove(e)
            guardar_equipos("equipos.csv", equipos)
            print("equipo borrado")
            return
    print("no encontrado")


# ========================= LOGIN ==========================

# usuario y contraseña "quemados"
USER = "admin"
PWD = "123456"

def login():
    print("login")
    user = input("usuario: ").strip()
    pwd = input("contraseña: ").strip()

    if user == USER and pwd == PWD:
        print("acceso permitido\n")
        return True
    else:
        print("usuario o contraseña incorrectos\n")
        return False




def menu():
    equipos = cargar_equipos("equipos.csv")

    while True:
        print("""
  menú 
1. ver equipos
2. agregar equipo
3. actualizar equipo
4. eliminar equipo
5. salir
""")

        op = input("opción: ")

        if op == "1":
            ver_equipos(equipos)
        elif op == "2":
            agregar_equipo(equipos)
        elif op == "3":
            actualizar_equipo(equipos)
        elif op == "4":
            eliminar_equipo(equipos)
        elif op == "5":
            print("saliendo...")
            break
        else:
            print("opción inválida")


# ========================= INICIO ==========================

if login():
    menu()
