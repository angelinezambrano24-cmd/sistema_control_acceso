# Encabezado inicial del sistema de control de acceso
print("========================================")
print("                 HOLA                 ")
print("========================================")

# Diccionario con los usuarios válidos y sus respectivas contraseñas
usuarios_validos = {
    "admin": "1234",
    "angeline": "2026"
}

# Límite máximo de intentos permitidos
intentos = 3

# Ciclo repetitivo mientras queden intentos disponibles
while intentos > 0:
    # Solicita usuario (sin espacios y en minúsculas) y contraseña (sin espacios)
    usuario = input("Ingrese su Usuario: ").strip().lower()
    password = input("Ingrese su contraseña: ").strip()

    # Verifica que el usuario exista y que la contraseña coincida
    if usuario in usuarios_validos and usuarios_validos[usuario] == password:
        print(f"Acceso concedido. ¡Bienvenido, {usuario}!")
        break
    else:
        # Descuenta un intento si las credenciales son incorrectas
        intentos -= 1
        if intentos > 0:
            print(f"Acceso denegado. Te quedan {intentos} intento(s).")
        else:
            # Alerta cuando se agotan los 3 intentos
            print("ALERTA: Acceso denegado. Se agotaron los intentos permitidos.")