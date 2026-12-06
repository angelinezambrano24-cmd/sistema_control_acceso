print("======================================")
print("               HOLA                 ")
print("======================================")

usuarios_validos = {
    "admin": "1234",
    "angeline": "2026"
}

intentos = 3

while intentos > 0:
    usuario = input("Ingrese su Usuario: ").strip().lower()
    password = input("Ingrese su Contraseña: ").strip()

    if usuario in usuarios_validos and usuarios_validos[usuario] == password:
        print(f"Acceso concedido. ¡Bienvenido, {usuario}!")
        break
    else:
        intentos -= 1
        if intentos > 0:
            print(f"Acceso denegado. Te quedan {intentos} intento(s).")
        else:
            print("ALERTA: Acceso denegado. Se agotaron los intentos permitidos.")