
"""
ORGANIZADOR DE DESCARGAS
========================
Organiza archivos por categorías, muestra un resumen
y guarda un historial de cada ejecución.
"""

from datetime import datetime
from pathlib import Path
import shutil
import time

# CONFIGURACIÓN
CARPETA = Path("descargas_de_prueba")
ARCHIVO_HISTORIAL = Path("historial.txt")

CATEGORIAS = {
    "Imagenes": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documentos": [".pdf", ".docx", ".xlsx", ".pptx", ".txt", ".csv"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav", ".m4a"],
    "Comprimidos": [".zip", ".rar", ".7z"],
}


def categoria_de(archivo):
    """Identifica la categoría según la extensión."""
    extension = archivo.suffix.lower()

    for categoria, extensiones in CATEGORIAS.items():
        if extension in extensiones:
            return categoria

    return "Otros"


def guardar_historial(registros):
    """Guarda la fecha y los archivos organizados."""
    if not registros:
        return

    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with ARCHIVO_HISTORIAL.open("a", encoding="utf-8") as archivo:
        archivo.write(
            f"=== Ejecución: {fecha_hora} "
            f"({len(registros)} archivos) ===\n"
        )

        for registro in registros:
            archivo.write(f"  {registro}\n")

        archivo.write("\n")


def organizar(carpeta):
    """Organiza los archivos y muestra un resumen."""

    if not carpeta.exists():
        print(f"Error: no existe la carpeta '{carpeta}'.")
        print("Ejecuta primero: python crear_desorden.py")
        return

    if not carpeta.is_dir():
        print(f"Error: '{carpeta}' no es una carpeta.")
        return

    inicio = time.perf_counter()

    categorias_resumen = list(CATEGORIAS.keys()) + ["Otros"]
    conteo = {categoria: 0 for categoria in categorias_resumen}
    registros = []

    archivos = [archivo for archivo in carpeta.iterdir() if archivo.is_file()]

    if not archivos:
        print("La carpeta no contiene archivos para organizar.")
        return

    for archivo in archivos:
        categoria = categoria_de(archivo)
        destino = carpeta / categoria
        destino.mkdir(exist_ok=True)

        ruta_destino = destino / archivo.name

        # Evita sobrescribir archivos con el mismo nombre.
        if ruta_destino.exists():
            print(f"Archivo omitido porque ya existe: {archivo.name}")
            continue

        try:
            shutil.move(str(archivo), str(ruta_destino))

            print(f"{archivo.name} -> {categoria}/")

            registros.append(f"{archivo.name} -> {categoria}/")
            conteo[categoria] += 1

        except OSError as error:
            print(f"Error al mover {archivo.name}: {error}")

    guardar_historial(registros)

    segundos = time.perf_counter() - inicio
    total = sum(conteo.values())

    print("\n========== RESUMEN ==========")

    for categoria in categorias_resumen:
        print(f"{categoria}: {conteo[categoria]}")

    print("-----------------------------")
    print(f"Total de archivos organizados: {total}")
    print(f"Tiempo de ejecución: {segundos:.3f} segundos")

    if registros:
        print(f"Historial guardado en: {ARCHIVO_HISTORIAL}")
    else:
        print("No se organizaron archivos en esta ejecución.")


if __name__ == "__main__":
    print(f"Organizando '{CARPETA}'...\n")
    organizar(CARPETA)
