# Gestor de Rendimiento Físico (TC1038)

Proyecto integrador final desarrollado en Python para la materia **TC1038 (Pensamiento Computacional Orientado a Objetos)** en el Tecnológico de Monterrey. El sistema permite calcular requerimientos calóricos y macronutrientes, estimar la fuerza máxima teórica (1RM), generar rutinas sugeridas, construir matrices de progresión semanal y conservar un historial persistente de entrenamientos.

## Autor
* **Nombre:** Andrés Mazariegos Hickman
* **Curso:** TC1038 — Proyecto Integrador Final
* **Repositorio:** [`[https://github.com/Darthsling/Proyecto-gestor-de-rendimiento-fisico](https://github.com/Darthsling/Proyecto-gestor-de-rendimiento-fisico)`](https://github.com/Darthsling/Proyecto-gestor-de-rendimiento-fisico/tree/main)

## Estructura del Proyecto
* `proyecto_final.py`: Programa principal que gestiona el menú interactivo (`match/case`), los cálculos biométricos y nutricionales, el registro de 1RM, la persistencia de datos y la visualización de matrices.
* `biblioteca_rendimiento.py`: Módulo propio importado por el programa principal que contiene funciones auxiliares para limpieza/formato de texto (`str`), generación de matrices 2D de progresión semanal y cálculos promedio por columnas.
* `historial_entrenamientos.txt`: Archivo de texto plano utilizado para almacenar y recuperar los registros de fuerza entre ejecuciones.
* `README.md`: Documentación general del proyecto e instrucciones de ejecución.

## Requisitos y Dependencias
* **Python 3.10 o superior** (requerido para el soporte de estructuras `match/case`).
* No requiere instalación de bibliotecas externas; utiliza únicamente la biblioteca estándar de Python (`random`) y el módulo propio `biblioteca_rendimiento.py`.

## Instrucciones de Ejecución
1. Descarga o clona este repositorio y asegúrate de que todos los archivos estén dentro de la **misma carpeta**.
2. Abre una terminal o consola dentro de esa carpeta (o abre la carpeta en Visual Studio Code).
3. Ejecuta el programa principal con el siguiente comando:

```bash
python proyecto_final.py
