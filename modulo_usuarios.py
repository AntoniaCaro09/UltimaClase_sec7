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
