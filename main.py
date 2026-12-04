# =============================================================================
# Gestor de solicitudes de Trade Marketing - Canal Moderno
# Proyecto Integrador Final - Python y Análisis de Datos (UNIMINUTO, 2026)
# Célula: ____________________
# Integrante 1 · Datos y estructura:      ____________________
# Integrante 2 · Lógica y seguimiento:   ____________________
# Integrante 3 · Análisis y visualización: __________________
# Integrante 4 · Calidad e integración:  ____________________
#
# Lee las solicitudes de ejecución en punto de venta desde un archivo CSV,
# las organiza, valida su estado, calcula indicadores y genera un gráfico.
# Ejecución:  python main.py   (desde la carpeta proyecto_final en VS Code)
# =============================================================================

# >>>>>>>>>> INTEGRANTE 1 · DATOS Y ESTRUCTURA <<<<<<<<<<
import csv                          # Sesión 9: lectura del archivo CSV
import statistics                   # Sesión 9: media y mediana
import matplotlib.pyplot as plt     # Sesión 9: visualización

# -----------------------------------------------------------------------------
# Constantes del programa (tuplas: valores que no deben cambiar)
# -----------------------------------------------------------------------------
ARCHIVO_CSV = "solicitudes.csv"
ARCHIVO_GRAFICO = "grafico_estados.png"
ESTADOS_PERMITIDOS = ("Pendiente", "En proceso", "Finalizada", "Cancelada")
ESTADOS_CERRADOS = ("Finalizada", "Cancelada")
PRIORIDADES = ("Alta", "Media", "Baja")
DIAS_LIMITE_ALTA = 5      # días máximos aceptados para una solicitud de prioridad Alta
LINEA = "=" * 70

# >>>>>>>>>> INTEGRANTE 2 · LÓGICA Y SEGUIMIENTO <<<<<<<<<<
# -----------------------------------------------------------------------------
# RF-01 · Presentación
# -----------------------------------------------------------------------------
print(LINEA)
print("  GESTOR DE SOLICITUDES DE TRADE MARKETING - CANAL MODERNO")
print(LINEA)
print("  Organiza y analiza las solicitudes de ejecución en punto de venta")
print("  (exhibiciones, precios, agotados, activaciones, material POP y")
print("  negociaciones) para saber qué está pendiente, qué requiere")
print("  seguimiento y cuánto tiempo toma gestionarlas.")
print(LINEA)

# >>>>>>>>>> INTEGRANTE 1 · DATOS Y ESTRUCTURA (continuación) <<<<<<<<<<
# -----------------------------------------------------------------------------
# RF-02 a RF-06 · Lectura, organización, tipos, limpieza y validación
# -----------------------------------------------------------------------------
registros = []              # RF-03: lista de diccionarios
ids_vistos = set()          # para detectar identificadores repetidos
ids_duplicados = []

with open(ARCHIVO_CSV, mode="r", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)                     # RF-02
    for fila in lector:
        # RF-05 · Limpieza básica con métodos de cadenas
        id_registro = fila["id_registro"].strip().upper()
        actividad = fila["actividad"].strip()
        actividad = actividad[0].upper() + actividad[1:]
        area = fila["area"].strip().title()
        categoria = fila["categoria"].strip().capitalize().replace("pop", "POP")
        prioridad = fila["prioridad"].strip().capitalize()
        estado = fila["estado"].strip().capitalize()
        seguimiento_txt = fila["requiere_seguimiento"].strip().lower()

        # RF-04 · Conversión de tipos
        dias_gestion = int(fila["dias_gestion"])
        horas_dedicadas = float(fila["horas_dedicadas"])
        requiere_seguimiento = seguimiento_txt in ("sí", "si")    # bool

        # >>> [Integrante 4 · Calidad: validación de estados]
        # RF-06 · Validación del estado contra la tupla de estados permitidos
        estado_valido = estado in ESTADOS_PERMITIDOS

        # >>> [Integrante 2 · Lógica: clasificación con condicionales]
        # RF-06 · Clasificación (semáforo) según prioridad, estado y días
        if not estado_valido:
            semaforo = "Revisar dato"
        elif estado in ESTADOS_CERRADOS:
            semaforo = "Cerrada"
        elif prioridad == "Alta" and dias_gestion > DIAS_LIMITE_ALTA:
            semaforo = "Rojo"
        elif prioridad == "Alta" or requiere_seguimiento:
            semaforo = "Amarillo"
        else:
            semaforo = "Verde"

        # >>> [Integrante 4 · Calidad: detección de IDs repetidos]
        if id_registro in ids_vistos:
            ids_duplicados.append(id_registro)
        ids_vistos.add(id_registro)

        # >>> [Integrante 1 · Datos: diccionario dentro de la lista]
        # RF-03 · Cada registro es un diccionario dentro de la lista
        registro = {
            "id_registro": id_registro,
            "actividad": actividad,
            "area": area,
            "categoria": categoria,
            "prioridad": prioridad,
            "estado": estado,
            "dias_gestion": dias_gestion,
            "horas_dedicadas": horas_dedicadas,
            "requiere_seguimiento": requiere_seguimiento,
            "estado_valido": estado_valido,
            "semaforo": semaforo,
        }
        registros.append(registro)

total = len(registros)
print(f"\nSe cargaron {total} registros desde '{ARCHIVO_CSV}'.")
if len(ids_duplicados) > 0:
    print(f"ATENCIÓN: identificadores repetidos: {ids_duplicados}")

# >>>>>>>>>> INTEGRANTE 2 · LÓGICA Y SEGUIMIENTO (menú) <<<<<<<<<<
# -----------------------------------------------------------------------------
# RF-11 · Menú interactivo con while
# -----------------------------------------------------------------------------
continuar = True
while continuar:
    print("\n" + LINEA)
    print("  MENÚ PRINCIPAL")
    print("  1) Ver resumen y gráfico")
    print("  2) Consultar solicitud por ID")
    print("  3) Listar solicitudes que requieren seguimiento")
    print("  4) Salir")
    print(LINEA)
    opcion = input("Seleccione una opción (1-4): ").strip()

    # >>>>>>>>>> INTEGRANTE 3 · ANÁLISIS Y VISUALIZACIÓN <<<<<<<<<<
    # =========================================================================
    # OPCIÓN 1 · Resumen (RF-07, RF-08, RF-09, RF-12, RF-13)
    # =========================================================================
    if opcion == "1":
        # RF-07 · Frecuencias por estado (contadores en un diccionario)
        conteo_estados = {}
        for estado in ESTADOS_PERMITIDOS:
            conteo_estados[estado] = 0
        invalidos = []
        for registro in registros:
            if registro["estado_valido"]:
                conteo_estados[registro["estado"]] += 1
            else:
                invalidos.append(registro)

        print("\n--- 1. REGISTROS POR ESTADO ---")
        print(f"{'Estado':<14}{'Cantidad':>10}{'Porcentaje':>13}")
        for estado in ESTADOS_PERMITIDOS:
            cantidad = conteo_estados[estado]
            porcentaje = cantidad / total * 100
            print(f"{estado:<14}{cantidad:>10}{porcentaje:>12.1f}%")
        if len(invalidos) > 0:
            porcentaje = len(invalidos) / total * 100
            print(f"{'No válido':<14}{len(invalidos):>10}{porcentaje:>12.1f}%")
            for registro in invalidos:
                print(f"   -> {registro['id_registro']} tiene el estado '{registro['estado']}', "
                      f"que no está en la lista permitida.")
        print(f"{'TOTAL':<14}{total:>10}{100:>12.1f}%")

        # Frecuencias por prioridad y semáforo
        conteo_prioridad = {"Alta": 0, "Media": 0, "Baja": 0}
        conteo_semaforo = {"Rojo": 0, "Amarillo": 0, "Verde": 0, "Cerrada": 0, "Revisar dato": 0}
        for registro in registros:
            if registro["prioridad"] in PRIORIDADES:
                conteo_prioridad[registro["prioridad"]] += 1
            conteo_semaforo[registro["semaforo"]] += 1

        print("\n--- 2. REGISTROS POR PRIORIDAD ---")
        for prioridad in PRIORIDADES:
            cantidad = conteo_prioridad[prioridad]
            print(f"{prioridad:<14}{cantidad:>10}{cantidad / total * 100:>12.1f}%")

        print("\n--- 3. SEMÁFORO DE GESTIÓN ---")
        print(f"Rojo     (Alta prioridad abierta con más de {DIAS_LIMITE_ALTA} días): {conteo_semaforo['Rojo']}")
        print(f"Amarillo (Alta prioridad o con seguimiento, en tiempo):     {conteo_semaforo['Amarillo']}")
        print(f"Verde    (abierta, sin alertas):                            {conteo_semaforo['Verde']}")
        print(f"Cerrada  (Finalizada o Cancelada):                          {conteo_semaforo['Cerrada']}")
        print(f"Revisar dato (estado no válido):                            {conteo_semaforo['Revisar dato']}")

        # RF-08 · Indicadores con statistics (listas como acumuladores)
        lista_dias = []
        lista_horas = []
        horas_totales = 0.0
        for registro in registros:
            lista_dias.append(registro["dias_gestion"])
            lista_horas.append(registro["horas_dedicadas"])
            horas_totales += registro["horas_dedicadas"]

        media_dias = statistics.mean(lista_dias)
        mediana_dias = statistics.median(lista_dias)
        media_horas = statistics.mean(lista_horas)

        print("\n--- 4. INDICADORES DE TIEMPO ---")
        print(f"Media de días de gestión:      {media_dias:.2f} días")
        print(f"Mediana de días de gestión:    {mediana_dias:.1f} días")
        print(f"Mínimo / máximo de días:       {min(lista_dias)} / {max(lista_dias)} días")
        print(f"Media de horas dedicadas:      {media_horas:.2f} horas")
        print(f"Total de horas dedicadas:      {horas_totales:.1f} horas")

        # RF-09 · Categorías y áreas únicas con set
        categorias = set()
        areas = set()
        for registro in registros:
            categorias.add(registro["categoria"])
            areas.add(registro["area"])

        print("\n--- 5. CATEGORÍAS Y CADENAS ÚNICAS ---")
        print(f"Categorías ({len(categorias)}): {', '.join(sorted(categorias))}")
        print(f"Cadenas    ({len(areas)}): {', '.join(sorted(areas))}")

        # Media de días por categoría (para identificar la más lenta)
        print("\n--- 6. MEDIA DE DÍAS POR CATEGORÍA ---")
        categoria_mas_lenta = ""
        media_mas_lenta = 0
        for categoria in sorted(categorias):
            dias_categoria = []
            for registro in registros:
                if registro["categoria"] == categoria:
                    dias_categoria.append(registro["dias_gestion"])
            media_categoria = statistics.mean(dias_categoria)
            print(f"{categoria:<14}{media_categoria:>8.1f} días  ({len(dias_categoria)} solicitudes)")
            if media_categoria > media_mas_lenta:
                media_mas_lenta = media_categoria
                categoria_mas_lenta = categoria

        # RF-13 · Conclusiones calculadas a partir de los resultados
        abiertas = conteo_estados["Pendiente"] + conteo_estados["En proceso"]
        porcentaje_abiertas = abiertas / total * 100
        print("\n--- 7. CONCLUSIONES ---")
        print(f"1. El {porcentaje_abiertas:.0f} % de las solicitudes ({abiertas} de {total}) sigue abierto "
              f"(Pendiente o En proceso); {conteo_semaforo['Rojo']} de ellas son de prioridad Alta y "
              f"superan {DIAS_LIMITE_ALTA} días, por lo que deben escalarse primero.")
        if media_dias > mediana_dias:
            print(f"2. La media de días ({media_dias:.1f}) es mayor que la mediana ({mediana_dias:.0f}): "
                  f"la mayoría de solicitudes se resuelve rápido, pero unos pocos casos muy largos "
                  f"elevan el promedio.")
        else:
            print(f"2. La media ({media_dias:.1f}) y la mediana ({mediana_dias:.0f}) de días son similares: "
                  f"los tiempos de gestión son homogéneos.")
        print(f"3. '{categoria_mas_lenta}' es la categoría más lenta ({media_mas_lenta:.1f} días en promedio); "
              f"conviene revisar su proceso con las cadenas.")
        if len(invalidos) > 0:
            print(f"4. Hay {len(invalidos)} registro(s) con estado no válido: se debe corregir la fuente "
                  f"de datos antes del próximo informe.")

        # RF-12 · Gráfico de barras construido con los conteos calculados
        etiquetas = []
        cantidades = []
        for estado in ESTADOS_PERMITIDOS:
            etiquetas.append(estado)
            cantidades.append(conteo_estados[estado])
        if len(invalidos) > 0:
            etiquetas.append("No válido")
            cantidades.append(len(invalidos))

        colores = ["#E07A1F", "#1F3A5F", "#2E7D4F", "#8A8A8A", "#B03A2E"]
        figura, eje = plt.subplots(figsize=(8, 5))
        barras = eje.bar(etiquetas, cantidades, color=colores[:len(etiquetas)])
        for i in range(len(barras)):
            porcentaje = cantidades[i] / total * 100
            eje.text(barras[i].get_x() + barras[i].get_width() / 2, cantidades[i] + 0.15,
                     f"{cantidades[i]} ({porcentaje:.0f} %)", ha="center", fontsize=10)
        eje.set_title(f"Solicitudes de trade marketing por estado (n = {total})")
        eje.set_xlabel("Estado")
        eje.set_ylabel("Cantidad de solicitudes")
        eje.set_ylim(0, max(cantidades) + 2)
        eje.spines["top"].set_visible(False)
        eje.spines["right"].set_visible(False)
        plt.tight_layout()
        plt.savefig(ARCHIVO_GRAFICO, dpi=150)
        print(f"\nGráfico guardado como '{ARCHIVO_GRAFICO}'. Cierre la ventana del gráfico para volver al menú.")
        plt.show()
        plt.close(figura)

    # >>>>>>>>>> INTEGRANTE 2 · LÓGICA Y SEGUIMIENTO (consultas) <<<<<<<<<<
    # =========================================================================
    # OPCIÓN 2 · Consulta por identificador (RF-10)
    # =========================================================================
    elif opcion == "2":
        buscado = input("Ingrese el ID de la solicitud (ej. TM005): ").strip().upper()
        encontrado = False
        for registro in registros:
            if registro["id_registro"] == buscado:
                encontrado = True
                print("\n--- DETALLE DE LA SOLICITUD ---")
                print(f"ID:                   {registro['id_registro']}")
                print(f"Actividad:            {registro['actividad']}")
                print(f"Cadena:               {registro['area']}")
                print(f"Categoría:            {registro['categoria']}")
                print(f"Prioridad:            {registro['prioridad']}")
                print(f"Estado:               {registro['estado']}")
                print(f"Días de gestión:      {registro['dias_gestion']}")
                print(f"Horas dedicadas:      {registro['horas_dedicadas']}")
                if registro["requiere_seguimiento"]:
                    print("Requiere seguimiento: Sí")
                else:
                    print("Requiere seguimiento: No")
                print(f"Semáforo:             {registro['semaforo']}")
                if not registro["estado_valido"]:
                    print("ATENCIÓN: el estado de este registro no está en la lista permitida.")
        # >>> [Integrante 4 · Calidad: validación de ID vacío o inexistente]
        if buscado == "":
            print("No ingresó ningún ID. Intente de nuevo.")
        elif not encontrado:
            print(f"No existe una solicitud con el ID '{buscado}'. Los IDs van de "
                  f"{registros[0]['id_registro']} a {registros[-1]['id_registro']}.")

    # =========================================================================
    # OPCIÓN 3 · Solicitudes que requieren seguimiento (RF-15)
    # =========================================================================
    elif opcion == "3":
        print("\n--- SOLICITUDES ABIERTAS QUE REQUIEREN SEGUIMIENTO ---")
        print(f"{'ID':<7}{'Prioridad':<11}{'Estado':<12}{'Días':>5}  {'Semáforo':<13}Actividad")
        contador = 0
        for registro in registros:
            if registro["requiere_seguimiento"] and registro["estado"] != "Finalizada" \
                    and registro["estado"] != "Cancelada":
                contador += 1
                print(f"{registro['id_registro']:<7}{registro['prioridad']:<11}{registro['estado']:<12}"
                      f"{registro['dias_gestion']:>5}  {registro['semaforo']:<13}{registro['actividad']}")
        if contador == 0:
            print("No hay solicitudes abiertas con seguimiento pendiente.")
        else:
            print(f"\nTotal: {contador} solicitudes requieren seguimiento.")

    # =========================================================================
    # OPCIÓN 4 · Salir
    # =========================================================================
    elif opcion == "4":
        continuar = False
        print("\nGracias por usar el gestor. ¡Hasta pronto!")

    # >>> [Integrante 4 · Calidad: validación de opción no válida]
    # Opción no válida
    else:
        print(f"La opción '{opcion}' no es válida. Escriba un número del 1 al 4.")
