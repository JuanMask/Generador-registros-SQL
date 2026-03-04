import random
from nombres import nombres
from telefonos import telefonos
from edades import edades
from deudas import deudas

CANTIDAD_REGISTROS = 30


def generar_correo(nombre):
    dominios = ["gmail.com", "hotmail.com", "outlook.com"]
    numero = random.randint(1, 999)
    dominio = random.choice(dominios)
    return f"{nombre.lower()}{numero}@{dominio}"


def generar_registros():
    registros = set()

    while len(registros) < CANTIDAD_REGISTROS:
        nombre = random.choice(nombres)
        telefono = random.choice(telefonos)
        edad = random.choice(edades)
        deuda = random.choice(deudas)
        correo = generar_correo(nombre)

        registro = (nombre, telefono, correo, edad, deuda)

        
        registros.add(registro)

    return list(registros)


def generar_script_sql(registros):
    with open("clientes_insert.sql", "w", encoding="utf-8") as archivo:

        archivo.write("INSERT INTO clientes (nombre, telefono, correo, edad, deuda) VALUES\n")

        valores = []
        for r in registros:
            nombre, telefono, correo, edad, deuda = r
            valores.append(
                f"('{nombre}', '{telefono}', '{correo}', {edad}, {str(deuda).lower()})"
            )

        archivo.write(",\n".join(valores))
        archivo.write(";")

    print("Archivo clientes_insert.sql generado correctamente.")


if __name__ == "__main__":
    registros = generar_registros()
    generar_script_sql(registros)