import csv
import os

def guardar_equipos(ruta, equipos):
    with open(ruta, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["equipo"])
        for e in equipos:
            writer.writerow([e["equipo"]])
    print("equipos guardados")

def cargar_equipos(ruta):
    equipos = []
    if not os.path.exists(ruta):
        return equipos
    with open(ruta, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            equipo = row[0]
            equipos.append({"equipo": equipo})
    return equipos

def agregar_equipo(equipos):
    while True:
        equipo = input("nombre del equipo: ").lower().strip()
        if any(c.isdigit() for c in equipo):
            print("solo letras")
            continue
        break

    confirmar = input("guardar equipo? (Y/N): ").upper()

    if confirmar == "Y":
        equipos.append({"equipo": equipo})
        guardar_equipos("equipos.csv", equipos)
        print("equipo guardado")
    else:
        print("no se guardó nada")

def ver_equipos(equipos):
    if not equipos:
        print("no hay equipos")
        return
    print("\n=== LISTA DE EQUIPOS ===")
    for e in equipos:
        print(f"{e['equipo']}")

def actualizar_equipo(equipos):
    if not equipos:
        print("no hay equipos")
        return
    nombre = input("equipo a actualizar: ").lower().strip()
    encontrado = False

    for e in equipos:
        if e["equipo"].lower() == nombre:
            nuevo = input("nuevo nombre del equipo (enter para saltar): ").lower().strip()
            if nuevo:
                e["equipo"] = nuevo
                guardar_equipos("equipos.csv", equipos)
            encontrado = True
            break

    if not encontrado:
        print("equipo no encontrado")

def eliminar_equipo(equipos):
    if not equipos:
        print("no hay equipos")
        return
    nombre = input("equipo a borrar: ").lower().strip()
    encontrado = False

    for e in equipos:
        if e["equipo"].lower() == nombre:
            confirmar = input("borrar? (Y/N): ").upper()
            if confirmar == "Y":
                equipos.remove(e)
                guardar_equipos("equipos.csv", equipos)
                print("equipo borrado")
                encontrado = True
            else:
                print("no se borró nada")
            break

    if not encontrado:
        print("equipo no encontrado")
