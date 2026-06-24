usuarios_list = []  # BD


# --------------- Validadores --------------------
def validar_sexo(sexo):
    while True:
        if sexo in ["M", "F"]:
            return True
        else:
            print("Error, es válido F o M")
            return False


def validar_password(password):
    if len(password.strip()) < 8:
        print("Error, min 8 caracteres")
        return False

    tiene_numero = False
    tiene_letra = False

    for caracter in password:
        if caracter.numeric():
            tiene_numero = True
        if caracter.isalpha():
            tiene_letra = True
    if " " in password:
        print("Error, no debe tener espacios")
        return False
    return tiene_numero and tiene_letra


def imprimir_usuario(usuario):
    print(f"""
        ------------------------------
        Nombre ususario: {usuario["nombre_usuario"]}
        Sexo: {usuario["sexo"]}
        Password: {usuario["password"]}
        """)


# --------------- Transacciones ------------------
def agregar_usuario():
    nombre = str(input("Ingrese nombre: ")).strip()
    if buscar_usuario(nombre):
        print("El usuario ya existe...")
        return
    
    sexo = str(input("Ingrese sexo M/F: ")).strip().upper()
    while not validar_sexo(sexo):
        print("Error, solo es válido F o M")
        return
    
    password = str(input("Ingrese contraseña: ")).strip()
    while not validar_password(password):
        print("Error, no puede ser vacio")
        return
    
    usuario = {
        "nombre": nombre,
        "sexo": sexo,
        "password": password
    }
    
    usuarios_list.append(usuario)

def eliminar_usuario():
    pass

def buscar_usuario(nombre):
    nombre = str(input("Ingrese nombre: ")).strip()
    usuario = buscar_usuario(nombre)
    if usuario:
        print(f"""
            Nombre: {usuario["nombre"]}
            Sexo: {usuario["sexo"]}
            Password: {usuario["password"]}
            """)
    else:
        print("Usuario no se encuentra en la BD")
