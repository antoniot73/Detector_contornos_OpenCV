# Detector_contornos_OpenCV
Ejemplo práctico: detector básico de bordes y contornos con OpenCV en Python
# Detector de Contornos con OpenCV 👁️

Este repositorio contiene una implementación técnica de **Visión Artificial** enfocada en la segmentación de imágenes y extracción de bordes. El proyecto ha sido desarrollado aprovechando las últimas capacidades de procesamiento de Windows 11 y Python.

## 💻 Especificaciones del Entorno de Desarrollo
Para asegurar la reproducibilidad del script `detector_contornos.py`, se detallan las especificaciones exactas del sistema utilizado:

* **Sistema Operativo:** Windows 11 Home (Versión 25H2) 🪟
* **Build del SO:** 26200.6584
* **Lenguaje:** Python 3.14.3 (64-bit) 🐍
* **IDE:** Visual Studio Code
* **Librerías:** OpenCV (`opencv-python`), NumPy

## 📁 Estructura del Repositorio
* `detector_contornos.py`: Lógica principal de procesamiento y detección.
* `imagen_ejemplo.jpg`: Imagen fuente utilizada para las pruebas de segmentación.

## 🚀 Metodología de Procesamiento
El flujo de trabajo implementado en el código sigue estos pasos:
1.  **Escala de Grises:** Simplificación de la matriz de píxeles para optimizar el cálculo.
2.  **Umbralización (Thresholding):** Creación de una máscara binaria para aislar objetos de interés.
3.  **Detección de Contornos:** Uso de `cv2.findContours` para localizar estructuras geométricas.
4.  **Visualización:** Dibujado de los contornos detectados sobre la imagen original.



## 🛠️ Instalación y Uso
1.  **Instalar dependencias:**
    ```powershell
    pip install opencv-python numpy
    ```
2.  **Ejecutar el script:**
    ```powershell
    python detector_contornos.py
    ```

> [!TIP]
> **Nota de Configuración:** El script está diseñado para ejecutarse en entornos **Windows 11 (25H2)** con **Python 3.14.3**. Se recomienda mantener estas versiones para garantizar la compatibilidad con las optimizaciones de hardware de OpenCV.

---
**Desarrollado por:** [antoniot73](https://github.com/antoniot73)
