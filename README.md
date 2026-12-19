# Sistema C: Aportes de una Asociación de Empleados

Aplicación de consola desarrollada en **Python** para la **Guía de Prácticas #01** de la asignatura **Estructura de Datos** (Unidad I: Tipos de datos).

- **Autor:** Anderson Johao Rodriguez Espinosa
- **Periodo académico:** 2026 –2027

## Descripción

El programa permite registrar, visualizar, consultar y resumir los aportes mensuales de los integrantes de una asociación de empleados, aplicando Programación Orientada a Objetos con encapsulamiento, arreglos/vectores, registros y una matriz numérica (`50 x 12`) para calcular totales y promedios por empleado y por mes.

## Requisitos

- Python 3.8 o superior (no requiere librerías externas).

## Cómo ejecutar el programa

1. Clona o descarga este repositorio.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta `python sistema_aportes.py` (o `python3 sistema_aportes.py` según el entorno).

## Explicación detallada del código y arquitectura (`sistema_aportes.py`)

El sistema implementa Programación Orientada a Objetos con **dos clases principales** y atributos privados (encapsulados con `__`):

### 1. Clase `RegistroAporte`

Representa un registro individual (un aporte).

- **Atributos encapsulados:** `__cedula` (`str`), `__nombres` (`str`), `__cargo` (`str`), `__mes` (`int`), `__valor` (`float`), `__al_dia` (`bool`) y `__codigo_estado` (`'A'` si está al día, `'P'` si está pendiente).
- **Conversiones explícitas:** dentro de `__init__` y `actualizar_aporte` se aplican `str()`, `int()`, `float()` y `bool()` para garantizar que cada atributo conserve su tipo exacto.
- **Métodos:** getters (`obtener_cedula`, `obtener_nombres`, `obtener_cargo`, `obtener_mes`, `obtener_valor`, `esta_al_dia`, `obtener_codigo_estado`), actualización (`actualizar_aporte`) y formato de salida (`mostrar_detalle`).

### 2. Clase `AsociacionEmpleados`

Gestiona el almacenamiento, las búsquedas y los reportes.

- **Vectores / arreglos:** `__cedulas_empleados` y `__nombres_empleados` (arreglos de tamaño fijo hasta `50` empleados) para indexar a cada integrante, además de `__registros` (arreglo lineal con capacidad `max_empleados * 12`) donde se guardan las instancias de `RegistroAporte`.
- **Matriz:** `__matriz_aportes` de dimensiones `50 x 12` (filas = empleados, columnas = meses de enero a diciembre), inicializada en `0.0`. Al registrar un aporte, el valor se acumula en `[indice_emp][mes - 1]`.
- **Tupla fija:** `__meses` con las etiquetas `"Ene"` a `"Dic"` para imprimir el encabezado del reporte.

### 3. Funciones de validación y control de errores

- `leer_texto_no_vacio`: impide campos vacíos.
- `leer_cedula`: exige exactamente 10 dígitos numéricos.
- `leer_entero_rango`: usa `try/except ValueError` y obliga a que el mes esté entre `1` y `12`.
- `leer_float_positivo`: usa `try/except ValueError` y exige montos mayores a `0.0`.
- `leer_estado_aporte`: solo acepta `'A'` (al día) o `'P'` (pendiente).

### 4. Menú principal (`ejecutar_menu`)

1. **Registrar aporte:** valida todos los campos y actualiza el vector y la matriz.
2. **Visualizar todos los aportes:** muestra de forma numerada los registros almacenados.
3. **Consultar aportes por criterio:** permite filtrar por cédula, mes o estado (`'A'`/`'P'`).
4. **Mostrar reporte de resumen:** imprime la matriz completa con totales y promedios por empleado y por mes.
5. **Salir:** finaliza la ejecución del sistema.

## Análisis de estructuras de datos

| Estructura | Uso en el sistema | Ventajas | Desventajas |
| :--- | :--- | :--- | :--- |
| Clases / Registros (`RegistroAporte`) | Agrupa los datos de cada aporte con atributos encapsulados. | Protege la integridad de los datos mediante encapsulamiento y permite reutilizar métodos como `mostrar_detalle()`. | Requiere mapear o recorrer los objetos para construir reportes tabulares agregados. |
| Vectores / Arreglos (`__registros`, `__cedulas_empleados`) | Almacena la lista de empleados y el historial secuencial de aportes. | Acceso rápido por índice y recorrido ordenado simple sin depender de librerías externas. | Tamaño máximo fijo (`50` empleados); si se supera el límite, hay que ampliar la capacidad en código. |
| Matriz (`__matriz_aportes[i][m]`) | Cruza cada empleado (fila) con los 12 meses (columna). | Cálculo inmediato y directo de totales y promedios por integrante y por mes. | Si hay muchos meses sin aportes, varias celdas quedan en `0.0`, usando memoria innecesaria. |

## Nota sobre la defensa en video (imposibilidad por micrófono)

La defensa en video no pudo grabarse con audio directo desde el micrófono del equipo debido a una falla de hardware/micrófono no operativo al momento de la entrega. Como respaldo y alternativa para la evaluación, se documenta en este repositorio y en el informe toda la explicación técnica del código, el flujo del menú, la validación de entradas inválidas y el análisis de estructuras.

## Declaración de uso de inteligencia artificial

- **Agente utilizado:** asistente de inteligencia artificial (Gemini).
- **Para qué se empleó:** estructurar el código en Python del Sistema C, organizar las dos clases encapsuladas, redactar la explicación técnica, el análisis de estructuras y este `README.md`.
- **Instrucciones principales:** cumplir los requisitos de la Guía de Prácticas #01 sin sustituir vectores ni matrices por otras colecciones, mantener el código sin comentarios (`#`) y alinear el informe con la rúbrica.
- **Cómo se verificó el resultado:** ejecutando localmente `sistema_aportes.py`, comprobando las cinco opciones del menú, revisando las conversiones de tipos y probando entradas inválidas antes de la entrega.






