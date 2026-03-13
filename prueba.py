import os

def menu():
    opcion = 1
    while opcion !=0:
        opcion = int(input("Seleccione una opcion:\n1. Crear \n2. Borrar \n3. leer \n4. Reescribir\n0.Salir\n"))  
        if opcion > 0 and opcion < 5:
                if opcion == 1:
                    crear()
                elif opcion ==2:
                    eliminar()
                elif opcion ==3:
                    leer()
                elif opcion ==4:
                    modificar()
                else:
                    print("Opcion no valida, intente de nuevo!\n")   
                        

    
def crear():
    try:
     f=open("prueba.agp.txt","x")
     print("el archivo ya existe")
    except:
        with    open("prueba.agp.txt", "w") as f:
            f.write(input("ingrese contenido del archivo\n")) 
def modificar():
    with open("prueba.agp.txt", "w") as f:
        f.write(input("Escriba la modificacion del archivo\n")) 

def leer():    
    with open("prueba.agp.txt") as f:
        print(f.read())          
    
    
def eliminar():
    os.remove("prueba.agp.txt")
    
    
menu()

