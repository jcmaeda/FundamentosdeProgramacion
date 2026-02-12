import json 
import os 
ARCHIVO = "persona.json" 
def cargar_personas():
    if not os.path.exists(ARCHIVO):
        return[]
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return json.load(f)
    
def guardar_personas(personas):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(personas, f, ensure_ascii=False, indent=2)

def agregar_persona(identificacion,nombre):
    personas = cargar_personas()
    personas.append({"id":identificacion,"nombre":nombre})
    guardar_personas(personas)

def listar_personas():
    personas=cargar_personas()
    if not personas:
            print("No hay personas registradas")
            return 
    for p in personas:
         print(f"ID: {p['id']} | Nombre: {p['nombre']}")
         

#agregar_persona("123", "Juan Perez")
#agregar_persona("456", "Ana Lopez")
#agregar_persona("7895554", "Luis Perez")
listar_personas()


    
                    

