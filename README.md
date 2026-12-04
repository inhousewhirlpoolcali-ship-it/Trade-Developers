# Gestor de solicitudes de Trade Marketing — Canal Moderno

Proyecto Integrador Final · **Python y Análisis de Datos** · UNIMINUTO Educación Continua · 2026
Autor: **Jorge Andrés Velásquez Ortiz**

## Propósito

En el canal moderno (cadenas, hipermercados y supermercados), el área de trade marketing recibe a diario solicitudes de ejecución en punto de venta: montar exhibiciones, corregir precios, reportar agotados, coordinar activaciones, instalar material POP y negociar espacios. Cuando estas solicitudes se manejan en chats y correos sueltos, no es claro qué está pendiente, qué se venció ni cuánto tiempo consume cada tipo de gestión.

Este programa de consola lee las solicitudes desde un archivo CSV, las organiza, valida su estado, las clasifica con un semáforo de gestión, calcula indicadores de tiempo y genera un gráfico de barras por estado, para que el responsable del área sepa **qué atender primero**.

## Estructura del proyecto

| Archivo | Contenido |
|---|---|
| `main.py` | Programa principal (lectura, procesamiento, menú, indicadores y gráfico). |
| `solicitudes.csv` | 25 solicitudes **ficticias** de trade marketing. |
| `grafico_estados.png` | Gráfico de barras que genera el programa (opción 1 del menú). |
| `requirements.txt` | Biblioteca externa necesaria (Matplotlib). |
| `README.md` | Este documento. |

## Cómo ejecutarlo

1. Tener instalado **Python 3.10 o superior** y **Visual Studio Code**.
2. Abrir la carpeta `proyecto_final` en VS Code (`Archivo → Abrir carpeta`).
3. Instalar Matplotlib desde la terminal de VS Code:
   ```bash
   pip install -r requirements.txt
   ```
4. Ejecutar el programa:
   ```bash
   python main.py
   ```
5. Elegir una opción del menú escribiendo el número y presionando Enter. Al ver el gráfico (opción 1), cerrar su ventana para volver al menú.

## Menú

| Opción | Qué hace |
|---|---|
| 1 | Resumen: registros por estado (cantidad y %), por prioridad, semáforo de gestión, media y mediana de días, categorías y cadenas únicas, media de días por categoría, conclusiones y gráfico de barras. |
| 2 | Consulta el detalle de una solicitud por su ID (por ejemplo `TM005`; también acepta `tm005`). |
| 3 | Lista las solicitudes que requieren seguimiento y siguen abiertas. |
| 4 | Sale del programa. |

Si el usuario escribe una opción distinta de 1 a 4, o un ID que no existe, el programa lo informa y vuelve al menú.

## Diseño de la solución (EPS)

| Entrada | Proceso | Salida |
|---|---|---|
| Archivo `solicitudes.csv` con ID, actividad, cadena, categoría, prioridad, estado, días de gestión, horas dedicadas y si requiere seguimiento. Opciones del menú e ID ingresados por el usuario. | Lee el CSV con `csv.DictReader`; limpia textos; convierte tipos; valida estados contra una tupla; clasifica con un semáforo; cuenta frecuencias; calcula media y mediana con `statistics`; identifica categorías únicas con `set`. | Detalle de una solicitud; resumen por estado y prioridad con porcentajes; indicadores de tiempo; lista de seguimiento; gráfico de barras; conclusiones. |

## Diccionario de datos

| Campo | Tipo en Python | Ejemplo | Descripción |
|---|---|---|---|
| `id_registro` | `str` | TM005 | Identificador único. |
| `actividad` | `str` | Negociar espacio adicional en cabecera | Descripción de la solicitud. |
| `area` | `str` | Hipermercado Centro | Cadena o punto de venta (nombres ficticios). |
| `categoria` | `str` | Negociación | Exhibición, Precios, Agotados, Activación, Material POP o Negociación. |
| `prioridad` | `str` | Alta | Alta, Media o Baja. |
| `estado` | `str` | En proceso | Pendiente, En proceso, Finalizada o Cancelada. |
| `dias_gestion` | `int` | 12 | Días transcurridos en la gestión. |
| `horas_dedicadas` | `float` | 6.0 | Horas de trabajo dedicadas. |
| `requiere_seguimiento` | `bool` | Sí → `True` | En el CSV se guarda como Sí/No. |

**Semáforo de gestión** (clasificación con `if / elif / else`):

| Semáforo | Regla |
|---|---|
| Revisar dato | El estado no está en la lista permitida. |
| Cerrada | Estado Finalizada o Cancelada. |
| Rojo | Prioridad Alta, abierta y con más de 5 días de gestión. |
| Amarillo | Prioridad Alta en tiempo, o requiere seguimiento. |
| Verde | Abierta y sin alertas. |

## Cumplimiento de requerimientos

| Requerimiento | Dónde se cumple en `main.py` |
|---|---|
| RF-01 Presentación | Encabezado con nombre y descripción del programa. |
| RF-02 Lectura | `csv.DictReader` sobre `solicitudes.csv` (25 registros). |
| RF-03 Organización | Cada fila es un diccionario guardado en la lista `registros`. |
| RF-04 Tipos | `int()` en días, `float()` en horas y comparación que produce `bool` en seguimiento. |
| RF-05 Limpieza | `strip()`, `upper()`, `lower()`, `title()` y `capitalize()`. |
| RF-06 Clasificación | Validación con la tupla `ESTADOS_PERMITIDOS` y semáforo con `if / elif / else`. |
| RF-07 Frecuencias | Contadores por estado y prioridad, con cantidades y porcentajes. |
| RF-08 Indicadores | `statistics.mean()` y `statistics.median()` de los días de gestión. |
| RF-09 Categorías únicas | `set` de categorías y de cadenas. |
| RF-10 Consulta | Opción 2: búsqueda por ID con `input()` y `for`. |
| RF-11 Menú | `while` con las opciones 1 a 4. |
| RF-12 Visualización | Gráfico de barras por estado con Matplotlib (`grafico_estados.png`). |
| RF-13 Conclusiones | Sección 7 del resumen, calculada con los resultados. |
| RF-14 Documentación | Este README y el repositorio en GitHub. |
| RF-15 Seguimiento | Opción 3: `requiere_seguimiento` es `True` y el estado no es Finalizada ni Cancelada (`and`, `!=`). |

## Resultados con los datos de prueba

- 25 solicitudes: 5 pendientes (20 %), 7 en proceso (28 %), 10 finalizadas (40 %), 2 canceladas (8 %) y 1 con estado no válido (4 %).
- Días de gestión: **media 5,12** y **mediana 4**; mínimo 1 y máximo 15 días.
- 6 categorías y 4 cadenas distintas. Negociación es la categoría más lenta (11,8 días en promedio).
- 11 solicitudes abiertas requieren seguimiento; 2 están en rojo (prioridad Alta con más de 5 días).

![Gráfico de solicitudes por estado](grafico_estados.png)

### Conclusiones

1. Casi la mitad de las solicitudes (48 %) sigue abierta. Las 2 de prioridad Alta que superan 5 días deben escalarse primero.
2. La media de días (5,1) es mayor que la mediana (4): la mayoría se resuelve rápido, pero unos pocos casos largos, sobre todo negociaciones, elevan el promedio.
3. Las negociaciones con las cadenas tardan casi 6 veces más que las correcciones de precio (11,8 vs. 2,0 días). Conviene tratarlas como un proceso aparte con fechas de compromiso.
4. Un registro tiene un estado no permitido ("Aprobada"). Validar los estados evita que esos datos distorsionen el informe.

## Casos de prueba realizados

| Entrada | Resultado esperado | Resultado obtenido |
|---|---|---|
| Opción `1` | Resumen completo y gráfico | ✅ |
| Opción `2` con `TM005` | Detalle de la solicitud | ✅ |
| Opción `2` con `tm005` (minúsculas) | Mismo detalle (se normaliza el ID) | ✅ |
| Opción `2` con `TM099` | Mensaje "No existe una solicitud…" | ✅ |
| Opción `2` vacía | Mensaje "No ingresó ningún ID" | ✅ |
| Opción `3` | 11 solicitudes con seguimiento | ✅ |
| Opción `7` o `abc` | Mensaje de opción no válida y vuelve al menú | ✅ |
| Registro con `" en proceso "`, `" exhibición "`, `media`, `si` | Se limpia a "En proceso", "Exhibición", "Media", `True` | ✅ |
| Registro con estado `Aprobada` | Se marca como "No válido" / "Revisar dato" | ✅ |
| Opción `4` | Sale del programa | ✅ |

## Herramientas

Python 3 · bibliotecas estándar `csv` y `statistics` · Matplotlib · Visual Studio Code · Git y GitHub.

## Datos

Todos los registros son **ficticios**. Los nombres de cadenas son genéricos y no corresponden a empresas ni a personas reales.
