"""
Ejemplo sencillo de OpenCV en Python:
detección de bordes y contornos sobre una imagen.

Requisitos:
    pip install opencv-python numpy

Ejecución:
    python detector_contornos.py
"""

import os
import logging
from typing import Tuple

import cv2
import numpy as np


def configurar_logger() -> None:
    """
    Configura el sistema de bitácora para mostrar eventos en consola.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )


def cargar_imagen(ruta_imagen: str) -> np.ndarray:
    """
    Carga una imagen desde disco.

    Args:
        ruta_imagen: Ruta del archivo de imagen.

    Returns:
        Imagen en formato BGR como arreglo NumPy.

    Raises:
        FileNotFoundError: Si el archivo no existe.
        ValueError: Si OpenCV no puede cargar la imagen.
    """
    if not os.path.exists(ruta_imagen):
        raise FileNotFoundError(f"No existe la imagen: {ruta_imagen}")

    imagen = cv2.imread(ruta_imagen)
    if imagen is None:
        raise ValueError(f"No fue posible cargar la imagen: {ruta_imagen}")

    logging.info("Imagen cargada correctamente: %s", ruta_imagen)
    logging.info(
        "Dimensiones: alto=%d, ancho=%d, canales=%d",
        imagen.shape[0],
        imagen.shape[1],
        imagen.shape[2],
    )
    return imagen


def preprocesar_imagen(imagen: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """
    Convierte la imagen a escala de grises y aplica suavizado gaussiano.

    Args:
        imagen: Imagen de entrada en BGR.

    Returns:
        Tupla con:
        - imagen en escala de grises
        - imagen suavizada
    """
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    suavizada = cv2.GaussianBlur(gris, (5, 5), 0)

    logging.info("Preprocesamiento completado: escala de grises + suavizado")
    return gris, suavizada


def detectar_bordes(
    imagen_suavizada: np.ndarray, umbral_bajo: int = 50, umbral_alto: int = 150
) -> np.ndarray:
    """
    Detecta bordes con el algoritmo de Canny.

    Args:
        imagen_suavizada: Imagen en escala de grises ya suavizada.
        umbral_bajo: Umbral inferior para Canny.
        umbral_alto: Umbral superior para Canny.

    Returns:
        Imagen binaria con los bordes detectados.
    """
    bordes = cv2.Canny(imagen_suavizada, umbral_bajo, umbral_alto)
    logging.info("Detección de bordes completada")
    return bordes


def extraer_y_dibujar_contornos(
    imagen: np.ndarray, bordes: np.ndarray, area_minima: float = 100.0
) -> Tuple[np.ndarray, int]:
    """
    Extrae contornos desde la imagen de bordes y dibuja los relevantes.

    Args:
        imagen: Imagen original.
        bordes: Imagen binaria con bordes.
        area_minima: Área mínima para conservar un contorno.

    Returns:
        Tupla con:
        - imagen anotada
        - cantidad de contornos válidos
    """
    imagen_anotada = imagen.copy()

    contornos, _ = cv2.findContours(
        bordes.copy(),
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE,
    )

    contador_validos = 0

    for contorno in contornos:
        area = cv2.contourArea(contorno)

        if area >= area_minima:
            contador_validos += 1
            x, y, w, h = cv2.boundingRect(contorno)

            cv2.rectangle(imagen_anotada, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(
                imagen_anotada,
                f"Obj {contador_validos}",
                (x, max(y - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                1,
                cv2.LINE_AA,
            )

    logging.info(
        "Contornos detectados: %d | Contornos válidos: %d",
        len(contornos),
        contador_validos,
    )
    return imagen_anotada, contador_validos


def guardar_resultados(
    carpeta_salida: str,
    gris: np.ndarray,
    suavizada: np.ndarray,
    bordes: np.ndarray,
    anotada: np.ndarray,
) -> None:
    """
    Guarda las imágenes resultantes en disco.

    Args:
        carpeta_salida: Carpeta donde se guardarán los resultados.
        gris: Imagen en escala de grises.
        suavizada: Imagen suavizada.
        bordes: Imagen de bordes.
        anotada: Imagen final con contornos dibujados.
    """
    os.makedirs(carpeta_salida, exist_ok=True)

    archivos = {
        "01_gris.png": gris,
        "02_suavizada.png": suavizada,
        "03_bordes.png": bordes,
        "04_anotada.png": anotada,
    }

    for nombre, imagen in archivos.items():
        ruta_salida = os.path.join(carpeta_salida, nombre)
        cv2.imwrite(ruta_salida, imagen)
        logging.info("Archivo guardado: %s", ruta_salida)


def mostrar_resultado(nombre_ventana: str, imagen: np.ndarray) -> None:
    """
    Muestra una imagen en pantalla.

    Args:
        nombre_ventana: Título de la ventana.
        imagen: Imagen a visualizar.
    """
    cv2.imshow(nombre_ventana, imagen)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def main() -> None:
    """
    Función principal del programa.
    """
    configurar_logger()

    ruta_imagen = "imagen_ejemplo.jpg"
    carpeta_salida = "salidas"

    try:
        imagen = cargar_imagen(ruta_imagen)
        gris, suavizada = preprocesar_imagen(imagen)
        bordes = detectar_bordes(suavizada, umbral_bajo=50, umbral_alto=150)
        anotada, total_objetos = extraer_y_dibujar_contornos(
            imagen,
            bordes,
            area_minima=100.0,
        )

        guardar_resultados(carpeta_salida, gris, suavizada, bordes, anotada)

        print("\n--- REPORTE DEL PROCESO ---")
        print(f"Imagen analizada     : {ruta_imagen}")
        print(f"Objetos detectados   : {total_objetos}")
        print(f"Carpeta de resultados: {carpeta_salida}")

        mostrar_resultado("Resultado anotado", anotada)

    except FileNotFoundError as exc:
        logging.error("Error de archivo: %s", exc)
        print("No se encontró la imagen. Verifica la ruta.")
    except ValueError as exc:
        logging.error("Error de lectura: %s", exc)
        print("La imagen no pudo procesarse correctamente.")
    except Exception as exc:
        logging.exception("Error inesperado: %s", exc)
        print("Ocurrió un error inesperado durante la ejecución.")


if __name__ == "__main__":
    main()
