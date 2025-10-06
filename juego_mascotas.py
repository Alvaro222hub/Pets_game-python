import random
import time
import sys

def animacion_3_puntos(a):
            for i in range(4):
                texto = a + "." * i
                sys.stdout.write("\r" + texto)
                sys.stdout.flush()
                time.sleep(0.5)
    
class Mascota:
    def __init__(self, nombre, edad, tipo, energia):
        self.nombre = nombre
        self.edad = edad
        self.tipo = tipo
        self.energia = energia
        
        
    @classmethod   
    def crear_mascota(cls):
        nombre = input("¿Cómo quieres que se llame tu mascota?\n")
        edad = int(input("¿Qué edad tiene tu mascota?\n"))
        tipo = input("¿Qué animal es tu mascota? (gato/perro/pájaro/tortuga)\n").lower()
            
        tipos_validos = {
                "perro": 200,
                "gato": 150,
                "pájaro": 100,
                "tortuga": 50
            }
            
        if tipo in tipos_validos:
            energia = tipos_validos[tipo]
            print(f"¡Tu nueva mascota ha sido adoptada!")                  
            return cls(nombre, edad, tipo, energia)
        
        else:
            print("Animal no válido")              
            pass
                                
        
    def juego_sin_dueño(self):
        posibilidades_energia = [10, 20, 30, 70, 100]
        energia_consumida = random.choice(posibilidades_energia)
        animacion_3_puntos("Tu mascota está jugando")
        
        print("\nJuego terminado")
        
        self.energia -= energia_consumida
        
        if energia_consumida == 10:
            print("Tu mascota se ha cansado un poquito")
        elif energia_consumida == 20:
            print("Tu mascota se ha cansado un poco")
        elif energia_consumida == 30:
            print("Tu mascota se ha cansado un poco")
        elif energia_consumida == 70:
            print("Tu mascota se ha cansado bastante")
        elif energia_consumida == 100:
            print("Tu mascota se ha cansado bastante")
            
        
        print(f"\nTu mascota tiene {self.energia} de energía")
        
    def juego_atrapar_objeto(self):
        
        while True:
            print("¿Qué quieres hacer?")
            print("1. Lanzar pelota")
            print("2. Quedarte la pelota")
            print("3. Fingir que lanzas la pelota")
            print("4. Dejar de jugar")
            respuesta = input("")
            
            opcion1 = f"¡{self.nombre} ha cogido la pelota!"
            opcion2 = f"{self.nombre} no ha cogido la pelota"
            
            opciones_mascota = [opcion1, opcion2]
            
            opcion_mascota = random.choice(opciones_mascota)
            
            if respuesta == "1":
                print("Pelota lanzada")
                animacion_3_puntos("Y")
                    
                print(opcion_mascota)
                
                self.energia -= 5
                continuar = input("Escribe 'c' para continuar: ")
                if continuar == "c":
                    continue
                            
            elif respuesta == "2":
                animacion_3_puntos("Esperando")

    
                print(f"¡{self.nombre} se ha cansado de esperar!")
                print(f"{self.nombre} te ha robado la pelota")
                
                self.energia -= 5
                continuar = input("Escribe 'c' para continuar: ")
                if continuar == "c":
                    continue
                
            elif respuesta == "3":
                print('"Pelota lanzada"')
                animacion_3_puntos("Y")

                print(f"{self.nombre} no ha encontrado la pelota")
                print(f"{self.nombre} te mira confundido")
                
                self.energia -= 5
                
                continuar = input("Escribe 'c' para continuar: ")
                if continuar == "c":
                    continue
                
            elif respuesta == "4":
                break
            
            else:
                print("Respuesta no válida")
                
                continuar = input("Escribe 'c' para continuar: ")
                if continuar == "c":
                    continue

    def dar_comer(self):
        print(f"¿Qué le quieres dar de comer a {self.nombre}?")
        print("1. Manzana")
        print("2. Pera")
        print("3. Maíz")
        print("4. Carne")
        
        comida = input("> ")
        
        if comida == "1":
            self.energia += 30
            print(f"{self.nombre} ha comido una manzana")
        elif comida == "2":
            self.energia += 20
            print(f"{self.nombre} ha comido una pera")
        elif comida == "3":
            self.energia += 40
            print(f"{self.nombre} ha comido un maíz")
        elif comida == "4":
            self.energia += 50
            print(f"{self.nombre} ha comido carne")
            
            
        else:
            print("Opción no válida")
                                
    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Tipo: {self.tipo}")
        print(f"Energía: {self.energia}")
        

print("-----*Simulador de mascotas*-----")

numero_mascotas = []
    
while True:
    print("¿Qué quieres hacer?")
    print("1. Adoptar mascota")
    print("2. Elegir mascota")
    print("3. Vender mascota")
    print("4. Ver lista de mascotas")
    print("5. Salir")
    
    respuesta = input("> ")
    

    
    if respuesta == "1":
            
            
        if len(numero_mascotas) >= 4:
            print("No puedes tener más mascotas")
        else: 
            mascota = Mascota.crear_mascota()
            numero_mascotas.append(mascota)
            
    elif respuesta == "2":
        if len(numero_mascotas) == 0:
            print("Todavía no tienes ninguna mascota")
        else:
            print("Elige una mascota:")
            for mascota in numero_mascotas:
                (print("-" + mascota.nombre))
            mascota_elegida = input("> ")
            
            nombres = [m.nombre for m in numero_mascotas]
            if mascota_elegida not in nombres:
                print("Esa mascota no existe")
                
            else:
                mascota_objeto = next(m for m in numero_mascotas if m.nombre.lower() == mascota_elegida.lower())
                
            
                print(f"------Menú de {mascota_elegida}------")
                print("¿Qué quieres hacer?")
                print(f"1. Dejar que {mascota_elegida} juegue")
                print("2. Jugar a la pelota")
                print(f"3. Mostrar información de {mascota_elegida}")
                print(f"4. Alimentar a {mascota_elegida}")
                print("5. Salir")
                
                respuesta = input("> ")
                
                if respuesta == "1":
                    mascota_objeto.juego_sin_dueño()
                    
                elif respuesta == "2":
                    mascota_objeto.juego_atrapar_objeto()
                    
                elif respuesta == "3":
                    mascota_objeto.mostrar_info()
                    
                elif respuesta == "4":
                    mascota_objeto.dar_comer()
                  
                
    elif respuesta == "3":
        
        if len(numero_mascotas) == 0:
            print("Todavía no tienes mascotas")
        else:
            print("Elige la mascota que quieras vender (escribe 's' para salir):")
            
            for mascota in numero_mascotas:
                    print(mascota.nombre)
                    
            nombre_a_vender = input("> ")
            if nombre_a_vender == "s":
                    continue
                
            elif nombre_a_vender not in numero_mascotas:
                    print("Esa mascota no existe")
                
            else:
                mascota_objeto = None
                for m in numero_mascotas:
                     if m.nombre == nombre_a_vender:
                        mascota_objeto = m
                        break
                    
                numero_mascotas.remove(mascota_objeto)
                print(f"Acabas de vender a {nombre_a_vender}")
        
            
    elif respuesta == "4":
        print("---Tus mascotas---")
        if numero_mascotas:
            for mascota in numero_mascotas:
                print("-" + mascota.nombre)
        else:
            print("No tienes mascotas todavía")
        
    elif respuesta == "5":
        print("Has salido")
        break
    
    else:
        print("Respuesta no válida")