
## ¿Qué problema resuelve?

Con el uso diario, la carpeta de Descargas se llena de fotos, documentos PDF, videos, canciones y archivos comprimidos mezclados en un mismo lugar, haciendo que encontrar cualquier archivo tome varios minutos.

Este script en Python revisa una carpeta desordenada y clasifica automáticamente cada archivo en una subcarpeta según su extensión: **Imagenes**, **Documentos**, **Videos**, **Musica**, **Comprimidos** y **Otros**.

## Resumen del conteo por categorías

Al finalizar la organización, el programa muestra la cantidad de archivos que fueron movidos a cada categoría y el total general.

Ejemplo de prueba con 56 archivos:

| Categoría | Cantidad |
|---|---:|
| Imagenes | 12 |
| Documentos | 16 |
| Videos | 7 |
| Musica | 6 |
| Comprimidos | 6 |
| Otros | 9 |
| **Total** | **56** |

Solo necesitas Python 3 instalado. No hay que instalar nada, ni crear un entorno virtual.

1. Clona este repositorio y entra a la carpeta del proyecto:

   ```bash
   git clone https://github.com/itztsukuyomi/Organizador-de-Descargas.git
   cd Organizador-de-Descargas
   ```

2. Genera la carpeta de prueba y ejecuta el organizador:

   ```bash
   python crear_desorden.py
   python organizador.py
   ```

Si `python` no funciona en tu computador, usa `py`.

`crear_desorden.py` se puede ejecutar las veces que quieras: siempre deja la carpeta revuelta otra vez. Así pruebas sin riesgo, sin tocar tus archivos reales.

## Ejemplo de salida

Al ejecutar `python organizador.py`, la consola muestra los archivos clasificados y el resumen del proceso.

## Lo que vas a aprender con este script

| Concepto | Dónde está en el código | Qué hace |
|---|---|---|
| **Variable** | `CARPETA = Path("descargas_de_prueba")` | Guarda un dato para usarlo después |
| **Diccionario** | `CATEGORIAS = {...}` | Relaciona cada categoría con sus extensiones |
| **Lista** | `[".jpg", ".jpeg", ".png"]` | Guarda varios valores en orden |
| **Función** | `def categoria_de(archivo):` | Un bloque de código reutilizable |
| **Ciclo `for`** | `for archivo in carpeta.iterdir():` | Repite una acción con cada archivo |
| **Condicional `if`** | `if extension in extensiones:` | Decide qué hacer según una condición |
| **Contador** | `movidos += 1` | Suma uno cada vez que mueve un archivo |
| **Módulos** | `import shutil`, `import time` | Permiten mover archivos y medir el tiempo |
| **f-string** | `f"Organicé {movidos} archivos"` | Inserta valores dentro de un texto |

## Cómo está organizado el código

1. **Configuración:** carpeta a ordenar y categorías.
2. **`categoria_de()`:** determina la categoría de cada archivo.
3. **`organizar()`:** recorre la carpeta, mueve archivos y calcula cantidades.
4. **`if __name__ == "__main__":`:** ejecuta el programa.

## Equipo

* Juan Manuel Saldarriaga (Líder)
* Jose
* Sebas
* Papelito
