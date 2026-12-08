from pathlib import Path
from dotenv import load_dotenv
import os


# Localizar la raíz del proyecto
ruta_proyecto = Path(__file__).resolve().parent.parent


# Cargar las variables del archivo .env
load_dotenv(ruta_proyecto / ".env")


# Consultar la configuración
nombre_aplicacion = os.getenv("APP_NAME")
entorno = os.getenv("APP_ENV")

print("Aplicación:", nombre_aplicacion)
print("Sistema de inventario iniciado correctamente")
print("Módulo de gestión de inventario en desarrollo")
print("Entorno:", entorno)
print("Sistema de inventario versión 2")

# Localizar el archivo de materiales
ruta_materiales = ruta_proyecto / "materiales.txt"


if ruta_materiales.is_file():

    contenido = ruta_materiales.read_text(encoding="utf-8")

    materiales = contenido.splitlines()

    print("Cantidad de materiales:", len(materiales))

    for material in materiales:
        print(material)

else:
    print("No se encontró el archivo de materiales")