import argparse
import os
import shutil

categorias = {
    "imagenes": {"jpg", "jpeg", "png", "gif", "webp"},
    "documentos": {"pdf", "doc", "docx", "xls", "xlsx", "txt"},
    "videos": {"mp4", "mkv", "avi", "mov"},
    "comprimidos": {"zip", "rar", "7z"},
    "audio": {"mp3", "wav", "flac"}
}

parser = argparse.ArgumentParser(
    description="Organizador de archivos por categorias"
)

parser.add_argument(
    "--input",
    required=True,
    help="Ruta de la carpeta a ordenar"
)

parser.add_argument(
    "--dry-run",
    action="store_true",
    help="Simula el movimiento sin aplicarlo"
)

args = parser.parse_args()

print("Carpeta seleccionada:", args.input)
print("Dry-run activado:", args.dry_run)


def clasificador(nombre_archivo: str, categorias: dict) -> str:
    os.path.splitext(nombre_archivo)
    _, extension = os.path.splitext(nombre_archivo)
    extension = extension.lower().lstrip(".")

    for categoria, extensiones in categorias.items():
        if extension in extensiones:
            return categoria

    return "otros"


def listar_archivos(ruta: str) -> list:
    archivos = []

    for nombre in os.listdir(ruta):
        ruta_completa = os.path.join(ruta, nombre)

        if os.path.isfile(ruta_completa):
            archivos.append(ruta_completa)

    return archivos


def planificar(archivos: list, categorias: dict) -> list[tuple[str, str]]:
    acciones = []

    for archivo in archivos:
        categoria = clasificador(archivo, categorias)
        nombre = os.path.basename(archivo)
        destino = os.path.join(categoria.capitalize(), nombre)
        acciones.append((archivo, destino))
    return acciones


def imprimir_resumen(acciones: list[tuple[str, str]]) -> None:
    conteo = {}

    for origen, destino in acciones:
        categoria = destino.split(os.sep)[0]
        conteo[categoria] = conteo.get(categoria, 0)+1

    print("\nResumen:")
    for categoria, cantidad in conteo.items():
        print(f"{categoria}:{cantidad}")


def mover_archivos(acciones: list[tuple[str, str]]):
    for origen, destino in acciones:
        carpeta_destino = os.path.dirname(destino)
        os.makedirs(carpeta_destino, exist_ok=True)

        if os.path.exists(destino):
            base, ext = os.path.splitext(destino)
            contador = 1
            nuevo_destino = f"{base} ({contador}){ext}"
            while os.path.exists(nuevo_destino):
                contador += 1
                nuevo_destino = f"{base} ({contador}){ext}"
            destino = nuevo_destino

        shutil.move(origen, destino)
        print(f"[Movido] {origen} -> {destino}")


archivos = listar_archivos(args.input)
acciones = planificar(archivos, categorias)

if args.dry_run:
    for origen, destino in acciones:
        print("[PLAN]", origen, "->", destino)
    imprimir_resumen(acciones)
else:
    mover_archivos(acciones)
    imprimir_resumen(acciones)
