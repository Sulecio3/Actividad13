# Diccionario principal de estudiantes
students = {}

#Se crea funcion para agregar estudiantes
def add_student():
  try:#Se crea un try en dado caso salga un error inesperado
    #Se le pide al usuario un Id para cada estudiante que ingrese
    idStu = input("Ingrese el ID del estudiante: ")
    if idStu in students:
        #Aqui se recorre el id en el diccionario para detectar si esta repetido o no
        print("Este Id ya esta en uso, intente otro")
        return
    #pide los datos en dado caso el Id no este repetido
    name = input("Ingrese el nombre completo: ")
    career = input("Ingrese la carrera: ")
    #se almacena los datos en el diccionario, teniendo de clave el Id
    students[idStu] = {
        "nombre": name,
        "carrera": career,
        "cursos": {}
    }
    print("Estudiante registrado correctamente.")
  except Exception as e:
      #Si se detecta un error inesperado saldra un mensaje
      print(f"Ocurrio un error al agregar el estudiante: {e}")


#Se crea la funcion de agregar curso
def add_subject():
  try:#Se crea un try en dado caso salga un error inesperado
    #Se pide el id otra vez para buscarlo en el diccionario
    idStu = input("Ingrese el ID del estudiante: ")
    if idStu not in students:
        #Se evalua y si el Id no se encuentra en el diccionario saldra un mensaje indicandolo
        print("Estudiante no encontrado.")
        return

    #Verificamos si el subdiccionario "cursos" existe, si no lo creamos vacio
    if "cursos" not in students[idStu]:
        students[idStu]["cursos"] = {}

    #Si se encontro el ID pedira el nombre del curso
    subject = input("Ingrese el nombre del curso: ")
    try:
        #Con un try se pide la nota en dado caso no ponga numeros
        note = float(input("Ingrese la nota final (0 a 100): "))
        if note < 0 or note > 100: #se evalua que la nota este entre 0 y 100
            print("La nota debe estar entre 0 y 100.")
            return
    except ValueError:
        #El except saldra en dado caso el usuario se confunda y ponga algo mas que solo numeros
        print("Debe ingresar un numero valido, intentelo de nuevo.")
        return
    #La nota se agrega al diccionario, accediendo a la clave, el subdicionario cursos y la materia
    students[idStu]["cursos"][subject] = note
    print("El curso y la nota estan registrados correctamente.")
  except Exception as e:
      # Si se detecta un error inesperado saldra un mensaje
      print(f"Ocurrio un error al agregar el curso: {e}")


#Se crea la funcion consultar estudiantes
def consult_students():
  try:  # Se crea un try en dado caso salga un error inesperado
    # Se pide el id otra vez para buscarlo en el diccionario
    idStu = input("Ingrese el ID del estudiante: ")
    if idStu not in students: #Se evalua y si el Id no se encuentra en el diccionario saldra un mensaje indicandolo
        print("Estudiante no encontrado.")
        return
    #Si encontro el estudiante, se guardara en una variable por aparte la parte del diccionario que lleva la clave
    stu = students[idStu]
    #Aqui imprime el nombre y la carrera que este guardada en la parte del diccionario de 'nombre' y 'carrera'
    print(f"\nNombre: {stu['nombre']}")
    print(f"Carrera: {stu['carrera']}")
    if stu["cursos"]: #Aqui se evalua si el estudiante ya tiene cursos o no
        print("Cursos:")
        for subject, note in stu["cursos"].items(): #En dado caso tenga cursos se recorrera con un ciclo la parte del diccionario
            print(f"Materia = {subject}, nota = {note}") #Mostrara los cursos encontrados al recorrer el diccionario
    else:
        #En dado caso la validacion anterior fallara, se mandara un mensaje diciendo que no hay cursos aun
        print("No tiene cursos registrados.")
  except Exception as e:
      # Si se detecta un error inesperado saldra un mensaje
      print(f"Ocurrio un error al consultar al estudiante: {e}")


#Se crea la funcion para calcular promedios
def calculate_averages():
  try:  # Se crea un try en dado caso salga un error inesperado
    # Se pide el id otra vez para buscarlo en el diccionario
    idStu = input("Ingrese el ID del estudiante: ")
    if idStu not in students: #Se evalua y si el Id no se encuentra en el diccionario saldra un mensaje indicandolo
        print("Estudiante no encontrado.")
        return
    #Si encontro el estudiante, se guardara en una variable por aparte la parte del diccionario que lleva la clave
    subject = students[idStu]["cursos"]
    if not subject: #Se evalua la variable para ver si hay cursos, en dado caso no, saldrá un mensaje por eso
        print("El estudiante no tiene cursos.")
        return
    try:
        sum = 0 #Se crea una variable que servira mas tarde
        for sub in subject:#Ciclo que recorre el diccionario en el apartado de curslos
            sum += subject[sub]#Sumara las notas de los cursos
        avarage = sum / len(subject) #Sacara el promedio con el valor de la variable sum y el largo de la variable subject
        #Se imprime el promedio de sus notas
        print(f"Promedio de notas: {avarage}")
    except ZeroDivisionError:
        # En caso de que no haya cursos, se evita una división por cero
        print("No se puede calcular el promedio porque no hay cursos registrados.")
  except Exception as e:
      # Si se detecta un error inesperado saldra un mensaje
      print(f"Ocurrio un error al calcular el promedio: {e}")


#Se crea la funcion para ver si aprueba o no
def verify_approval():
  try:  # Se crea un try en dado caso salga un error inesperado
    # Se pide el id otra vez para buscarlo en el diccionario
    idStu = input("Ingrese el ID del estudiante: ")
    if idStu not in students:  # Se evalua y si el Id no se encuentra en el diccionario saldra un mensaje indicandolo
        print("Estudiante no encontrado.")
        return
    # Si encontro el estudiante, se guardara en una variable por aparte la parte del diccionario que lleva la clave
    subject = students[idStu]["cursos"]
    if not subject: #Se evalua la variable para ver si hay cursos, en dado caso no, saldrá un mensaje por eso
        print("El estudiante no tiene cursos.")
        return
    for sub in subject: #Se crea un ciclo que recorrera una variable independiente en la variable donde estan los cursos del estudiante
        if subject[sub] < 61: #Si se detecta que el curso esta a menos de 61, reprobara algun curso
            print("El estudiante no aprueba todos sus cursos")
            return
    print("El estudiante aprueba todos sus cursos") #Si no entra en esa validacion significa que aprobo todos los cursos y saldra un mensaje indicandolo
  except Exception as e:
      # Si se detecta un error inesperado saldra un mensaje
      print(f"Ocurrio un error al verificar la aprobación: {e}")


#Se crea funcion para mostrar todos los estudiantes
def show_all():
    if not students: #Se hace una validacion para ver si hay datos en el diccionario, si no encuentra nada lo indicara con un mensaje
        print("No hay estudiantes registrados, ingrese uno")
        return
    for idStu, stu in students.items(): #Recorre el diccionario con la clave
        #Imprime los datos encontrados del diccionario
        print(f"\nID: {idStu}")
        print(f"Nombre: {stu['nombre']}")
        print(f"Carrera: {stu['carrera']}")
        if stu["cursos"]:#Se hace un validacion para ver si hay cursos disponibles o no
            #Se imprimen los cursos que estan en el diccionario
            print("   Cursos:")
            for subject, note in stu["cursos"].items():  # En dado caso tenga cursos se recorrera con un ciclo la parte del diccionario
                print(f"Materia = {subject}, nota = {note}")  # Mostrara los cursos encontrados al recorrer el diccionario
        else:
            #En dado caso la validacion tire que no encontro cursos en el diccionario saldra un mensaje indicandolo
            print("No tiene cursos registrados.")


#Se crea el menu principal con todas sus opciones
while True:
    try:#Este try estrara por si se cometen errores al ingresar las opciones, para que no se pare el programa
        #Se mostrara todas las opciones del menu
        print("\n---Menu de gestion academica---")
        print("1. Agregar estudiante")
        print("2. Agregar curso con nota")
        print("3. Consultar estudiante")
        print("4. Calcular promedio")
        print("5. Verificar si aprueba")
        print("6. Mostrar todos los estudiantes")
        print("7. Salir")
        #Se le pedira al usuario que seleccione un opcion
        option = int(input("Seleccione una opcion: "))
        match option:#Aqui estaran todas las opciones y dependiendo que seleccione el usuario se llamara a la funcion pertinente
            case 1:
                add_student()#Selecciono agregar estudiante, se llama a la funcion de agregar estudiante
            case 2:
                add_subject()#Selecciono agregar curso, se llama a la funcion de agregar curso
            case 3:
                consult_students()#Selecciono consultar estudiante se llama a la funcion consultar estudiante
            case 4:
                calculate_averages()#Selecciono consultar promedios, se llama a la funcion consultar promedios
            case 5:
                verify_approval()#Selecciono verificar si aprobo, se llama a la funcion de verificar si aprobo
            case 6:
                show_all()#Selecciono mostrar estudiantes, se llama a la funcion mostrar estudiantes
            case 7:
               print("Saliendo del programa") #Decidio salir del pograma asi que se le pondra un mensaje indicandole eso
               break
            case _:
                print("Opcion no valida, intentelo de nuevo") #En dado caso ingrese una opcion que no este en el menu
    except ValueError:#Aqui le indicara al usuario que tiene que escribir un numero
        print("Debe ingresar un numero.")
    except Exception as e:#Aqui saldra un mensaje en dado caso haya un error inesperado
        print(f"Error inesperado: {e}")
