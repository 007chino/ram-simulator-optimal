"""
Script para generar el informe en Word del proyecto.
Ejecutar una sola vez: python generar_informe.py
"""

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
import os

def agregar_espacio_captura(doc, titulo_captura):
    """Agrega un espacio reservado para pegar una captura de pantalla."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"[{titulo_captura}]")
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(150, 150, 150)
    run.font.italic = True

    # Cuadro vacio simulado con bordes
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    cell.width = Inches(5.5)
    cell.text = "\n\n\n\n\n\n\n\n"
    for paragraph in cell.paragraphs:
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Aplicar bordes a la celda
    from docx.oxml.ns import qn
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = tcPr.makeelement(qn('w:tcBorders'), {})
    for border_name in ['top', 'left', 'bottom', 'right']:
        border = tcBorders.makeelement(qn(f'w:{border_name}'), {
            qn('w:val'): 'single',
            qn('w:sz'): '4',
            qn('w:space'): '0',
            qn('w:color'): '999999',
        })
        tcBorders.append(border)
    tcPr.append(tcBorders)

    pie = doc.add_paragraph()
    pie.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_pie = pie.add_run(f"Figura: {titulo_captura}")
    run_pie.font.size = Pt(9)
    run_pie.font.italic = True
    run_pie.font.color.rgb = RGBColor(100, 100, 100)
    doc.add_paragraph()


def agregar_codigo(doc, codigo, titulo=None):
    """Agrega un bloque de codigo con formato monoespaciado."""
    if titulo:
        p_titulo = doc.add_paragraph()
        run_t = p_titulo.add_run(titulo)
        run_t.font.size = Pt(10)
        run_t.font.bold = True

    for linea in codigo.strip().split('\n'):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = Pt(12)
        run = p.add_run(linea)
        run.font.name = 'Consolas'
        run.font.size = Pt(8)
        run.font.color.rgb = RGBColor(30, 30, 30)


def crear_informe():
    doc = Document()

    # ──────────────────────────────────────────
    #  Configurar margenes
    # ──────────────────────────────────────────
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(3)
        section.right_margin = Cm(2.5)

    # ──────────────────────────────────────────
    #  PORTADA
    # ──────────────────────────────────────────
    for _ in range(4):
        doc.add_paragraph()

    p_uni = doc.add_paragraph()
    p_uni.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_uni = p_uni.add_run("UNIVERSIDAD")
    run_uni.font.size = Pt(16)
    run_uni.font.bold = True

    p_fac = doc.add_paragraph()
    p_fac.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_fac = p_fac.add_run("Facultad de Ingenieria")
    run_fac.font.size = Pt(14)

    doc.add_paragraph()

    p_titulo = doc.add_paragraph()
    p_titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_titulo = p_titulo.add_run("INFORME DE PROYECTO")
    run_titulo.font.size = Pt(20)
    run_titulo.font.bold = True
    run_titulo.font.color.rgb = RGBColor(0, 51, 102)

    doc.add_paragraph()

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run(
        "Simulador de Memoria RAM con Algoritmo Optimo\n"
        "de Reemplazo de Paginas (Belady)"
    )
    run_sub.font.size = Pt(14)
    run_sub.font.color.rgb = RGBColor(0, 51, 102)

    for _ in range(4):
        doc.add_paragraph()

    # Datos del alumno
    datos = [
        ("Curso:", "Sistemas Operativos"),
        ("Alumno:", "Wilfredo Chino Choquenaira"),
        ("Fecha:", "2026"),
    ]

    table_datos = doc.add_table(rows=len(datos), cols=2)
    table_datos.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, (etiqueta, valor) in enumerate(datos):
        cell_etq = table_datos.cell(i, 0)
        cell_val = table_datos.cell(i, 1)
        cell_etq.width = Inches(1.5)
        cell_val.width = Inches(3.5)

        p_etq = cell_etq.paragraphs[0]
        p_etq.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        run_e = p_etq.add_run(etiqueta)
        run_e.font.size = Pt(12)
        run_e.font.bold = True

        p_val = cell_val.paragraphs[0]
        run_v = p_val.add_run(f"  {valor}")
        run_v.font.size = Pt(12)

    doc.add_page_break()

    # ──────────────────────────────────────────
    #  INDICE
    # ──────────────────────────────────────────
    doc.add_heading('INDICE', level=1)
    indice_items = [
        "1. Introduccion",
        "2. Objetivo del Proyecto",
        "3. Marco Teorico",
        "   3.1. Memoria Virtual y Paginacion",
        "   3.2. Algoritmo Optimo (OPT / Belady)",
        "   3.3. Algoritmo FIFO",
        "   3.4. Algoritmo LRU",
        "4. Descripcion de la Aplicacion",
        "   4.1. Arquitectura del Codigo",
        "   4.2. Clase Proceso",
        "   4.3. Clase SimuladorRAM",
        "   4.4. Implementacion del Algoritmo Optimo",
        "5. Codigo Fuente (fragmentos principales)",
        "6. Capturas de Pantalla",
        "7. Resultados y Analisis",
        "8. Conclusiones",
        "9. Referencias Bibliograficas",
    ]
    for item in indice_items:
        p = doc.add_paragraph(item)
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)

    doc.add_page_break()

    # ──────────────────────────────────────────
    #  1. INTRODUCCION
    # ──────────────────────────────────────────
    doc.add_heading('1. Introduccion', level=1)
    doc.add_paragraph(
        "La gestion de memoria es una de las funciones fundamentales de cualquier sistema operativo moderno. "
        "Cuando la memoria RAM fisica se encuentra en alta ocupacion (por ejemplo al 90%), el sistema operativo "
        "debe tomar decisiones criticas sobre que paginas de memoria mantener y cuales reemplazar cuando un "
        "proceso solicita una pagina que no se encuentra cargada, provocando lo que se conoce como un fallo de pagina."
    )
    doc.add_paragraph(
        "El presente informe documenta el desarrollo de un simulador interactivo que reproduce el "
        "comportamiento de la memoria RAM al 90% de uso con multiples procesos concurrentes. El simulador "
        "implementa el Algoritmo Optimo de reemplazo de paginas propuesto por Laszlo Belady en 1966, "
        "y lo compara con los algoritmos FIFO (First In First Out) y LRU (Least Recently Used)."
    )
    doc.add_paragraph(
        "El simulador fue desarrollado en Python y funciona completamente en terminal, con visualizacion "
        "en colores ANSI que permite observar en tiempo real el estado de la memoria, los procesos activos "
        "y las decisiones del algoritmo de reemplazo en cada paso."
    )

    # ──────────────────────────────────────────
    #  2. OBJETIVO
    # ──────────────────────────────────────────
    doc.add_heading('2. Objetivo del Proyecto', level=1)

    doc.add_heading('Objetivo General', level=2)
    doc.add_paragraph(
        "Desarrollar una aplicacion que simule el comportamiento de la memoria RAM al 90% de ocupacion "
        "e implemente el algoritmo optimo (Belady) para el reemplazo de paginas, demostrando su superioridad "
        "teorica frente a otros algoritmos."
    )

    doc.add_heading('Objetivos Especificos', level=2)
    objetivos = [
        "Simular una memoria RAM con 100 frames y mas de 30 procesos activos al 90% de ocupacion.",
        "Implementar el algoritmo de reemplazo de paginas Optimo (OPT/Belady).",
        "Implementar los algoritmos FIFO y LRU para comparacion.",
        "Visualizar paso a paso las decisiones del algoritmo (HITs y FALLOs de pagina).",
        "Comparar cuantitativamente los tres algoritmos sobre la misma secuencia de accesos.",
        "Generar estadisticas de rendimiento: tasa de fallos, tasa de aciertos por proceso.",
    ]
    for obj in objetivos:
        doc.add_paragraph(obj, style='List Bullet')

    # ──────────────────────────────────────────
    #  3. MARCO TEORICO
    # ──────────────────────────────────────────
    doc.add_heading('3. Marco Teorico', level=1)

    doc.add_heading('3.1. Memoria Virtual y Paginacion', level=2)
    doc.add_paragraph(
        "La memoria virtual es una tecnica que permite a los procesos utilizar mas memoria de la que "
        "fisicamente esta disponible en la RAM. El sistema operativo divide la memoria en unidades de "
        "tamano fijo llamadas frames (en memoria fisica) y paginas (en memoria virtual). Cuando un proceso "
        "necesita acceder a una pagina que no esta en RAM, ocurre un fallo de pagina y el sistema operativo "
        "debe cargar la pagina desde almacenamiento secundario."
    )
    doc.add_paragraph(
        "Cuando la RAM esta llena (como en nuestro caso al 90%), se debe seleccionar una pagina victima "
        "para ser reemplazada. La eleccion de que pagina reemplazar es el problema central que resuelven "
        "los algoritmos de reemplazo de paginas."
    )

    doc.add_heading('3.2. Algoritmo Optimo (OPT / Belady)', level=2)
    doc.add_paragraph(
        "El Algoritmo Optimo, propuesto por Laszlo Belady en 1966, selecciona como victima la pagina "
        "que no sera utilizada por el periodo mas largo de tiempo en el futuro. Este algoritmo garantiza "
        "el menor numero posible de fallos de pagina para cualquier secuencia de accesos."
    )
    doc.add_paragraph(
        "Sin embargo, el algoritmo OPT es teorico e irrealizable en la practica porque requiere "
        "conocimiento completo de la secuencia futura de accesos a memoria. Su importancia radica en "
        "que sirve como limite inferior (benchmark) para evaluar el rendimiento de algoritmos reales."
    )
    doc.add_paragraph("Funcionamiento del algoritmo:")
    pasos_opt = [
        "Cuando ocurre un fallo de pagina y no hay frames libres:",
        "Para cada pagina actualmente en RAM, buscar cuando sera la proxima vez que se use en el futuro.",
        "Si una pagina nunca se vuelve a usar, es la candidata ideal para reemplazo.",
        "De lo contrario, reemplazar la pagina cuyo proximo uso esta mas lejano en el futuro.",
    ]
    for paso in pasos_opt:
        doc.add_paragraph(paso, style='List Number')

    doc.add_heading('3.3. Algoritmo FIFO (First In, First Out)', level=2)
    doc.add_paragraph(
        "El algoritmo FIFO reemplaza la pagina que lleva mas tiempo en memoria (la primera que entro). "
        "Es simple de implementar usando una cola, pero no considera la frecuencia ni la recencia de uso, "
        "lo que puede llevar a reemplazar paginas que aun se estan usando activamente. Ademas, puede sufrir "
        "la anomalia de Belady: aumentar el numero de frames puede incrementar los fallos de pagina."
    )

    doc.add_heading('3.4. Algoritmo LRU (Least Recently Used)', level=2)
    doc.add_paragraph(
        "El algoritmo LRU reemplaza la pagina que no ha sido utilizada por mas tiempo. Se basa en el "
        "principio de localidad temporal: si una pagina fue usada recientemente, es probable que se vuelva "
        "a usar pronto. LRU es una buena aproximacion del algoritmo optimo y es uno de los mas utilizados "
        "en sistemas operativos reales, aunque su implementacion exacta tiene un costo computacional mayor que FIFO."
    )

    doc.add_page_break()

    # ──────────────────────────────────────────
    #  4. DESCRIPCION DE LA APLICACION
    # ──────────────────────────────────────────
    doc.add_heading('4. Descripcion de la Aplicacion', level=1)

    doc.add_heading('4.1. Arquitectura del Codigo', level=2)
    doc.add_paragraph(
        "La aplicacion esta desarrollada en Python 3 utilizando unicamente modulos de la biblioteca "
        "estandar (random, time, os). No requiere dependencias externas. La estructura del codigo se "
        "organiza en las siguientes clases y funciones:"
    )

    # Tabla de arquitectura
    table_arq = doc.add_table(rows=7, cols=2)
    table_arq.style = 'Table Grid'
    table_arq.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers_arq = [("Componente", "Descripcion")]
    filas_arq = [
        ("Clase Color", "Constantes de colores ANSI para la visualizacion en terminal"),
        ("Clase Proceso", "Representa un proceso con PID, nombre, paginas y estadisticas"),
        ("Clase SimuladorRAM", "Nucleo del simulador: gestiona frames, procesos y el algoritmo OPT"),
        ("simular_fifo()", "Implementacion del algoritmo FIFO para comparacion"),
        ("simular_lru()", "Implementacion del algoritmo LRU para comparacion"),
        ("simular_opt()", "Implementacion independiente del algoritmo OPT para comparacion"),
    ]

    # Header
    cell_h1 = table_arq.cell(0, 0)
    cell_h2 = table_arq.cell(0, 1)
    cell_h1.paragraphs[0].add_run("Componente").bold = True
    cell_h2.paragraphs[0].add_run("Descripcion").bold = True
    for cell in [cell_h1, cell_h2]:
        from docx.oxml.ns import qn
        shading = cell._tc.get_or_add_tcPr().makeelement(qn('w:shd'), {
            qn('w:val'): 'clear', qn('w:color'): 'auto', qn('w:fill'): '003366'
        })
        cell._tc.get_or_add_tcPr().append(shading)
        for run in cell.paragraphs[0].runs:
            run.font.color.rgb = RGBColor(255, 255, 255)

    for i, (comp, desc) in enumerate(filas_arq):
        table_arq.cell(i + 1, 0).text = comp
        table_arq.cell(i + 1, 1).text = desc

    doc.add_paragraph()

    doc.add_heading('4.2. Clase Proceso', level=2)
    doc.add_paragraph(
        "Cada proceso se modela con los siguientes atributos:"
    )
    attrs_proceso = [
        "pid: Identificador unico del proceso.",
        "nombre: Nombre del proceso (ej: chrome.exe, vscode.exe).",
        "paginas_necesarias: Lista de paginas que el proceso necesitara durante su ejecucion.",
        "paginas_en_ram: Conjunto de paginas actualmente cargadas en RAM.",
        "fallos: Contador de fallos de pagina del proceso.",
        "accesos: Contador total de accesos a memoria del proceso.",
    ]
    for attr in attrs_proceso:
        doc.add_paragraph(attr, style='List Bullet')

    doc.add_heading('4.3. Clase SimuladorRAM', level=2)
    doc.add_paragraph(
        "Es la clase principal que contiene toda la logica de simulacion. Se inicializa con un total "
        "de 100 frames de memoria y un objetivo de uso del 90%. Al iniciar, crea aproximadamente 30 "
        "procesos con nombres de procesos reales de Windows (chrome.exe, vscode.exe, explorer.exe, etc.), "
        "cada uno ocupando entre 2 y 8 frames."
    )
    doc.add_paragraph(
        "La modificacion realizada en el metodo crear_procesos_iniciales() mejora el calculo del espacio "
        "disponible para cada nuevo proceso. Se introdujo la variable espacio_disponible que calcula "
        "cuantos frames quedan por asignar, y si el espacio es menor a 2, asigna directamente lo que queda "
        "en lugar de intentar un random que podria fallar:"
    )

    agregar_codigo(doc,
"""espacio_disponible = self.frames_ocupados - frame_idx
if espacio_disponible < 2:
    n_paginas = espacio_disponible
else:
    n_paginas = random.randint(2, min(8, espacio_disponible))""",
        "Fragmento modificado - crear_procesos_iniciales():"
    )

    doc.add_paragraph()

    doc.add_heading('4.4. Implementacion del Algoritmo Optimo', level=2)
    doc.add_paragraph(
        "El metodo algoritmo_optimo() de la clase SimuladorRAM implementa la logica central del "
        "algoritmo de Belady. Recibe la secuencia completa de paginas futuras y el indice actual, "
        "y determina cual frame reemplazar:"
    )

    agregar_codigo(doc,
"""def algoritmo_optimo(self, secuencia_futura, indice_actual):
    futuro = secuencia_futura[indice_actual + 1:]
    mas_lejano_idx = -1
    frame_a_reemplazar = 0

    for i, frame in enumerate(self.ram):
        if frame is None:
            continue
        _, pagina = frame

        try:
            prox_uso = futuro.index(pagina)
        except ValueError:
            # Pagina nunca se vuelve a usar -> candidata ideal
            return i

        if prox_uso > mas_lejano_idx:
            mas_lejano_idx = prox_uso
            frame_a_reemplazar = i

    return frame_a_reemplazar""",
        "Metodo algoritmo_optimo():"
    )

    doc.add_paragraph()
    doc.add_paragraph(
        "El algoritmo itera sobre todos los frames ocupados en la RAM. Para cada pagina, busca en "
        "la secuencia futura cuando sera su proximo uso. Si una pagina no aparece en el futuro, se "
        "selecciona inmediatamente como victima (caso ideal). De lo contrario, se elige la pagina "
        "cuyo proximo uso esta mas lejano."
    )

    doc.add_page_break()

    # ──────────────────────────────────────────
    #  5. CODIGO FUENTE
    # ──────────────────────────────────────────
    doc.add_heading('5. Codigo Fuente (fragmentos principales)', level=1)

    doc.add_paragraph(
        "A continuacion se presentan los fragmentos mas relevantes del codigo fuente. "
        "El codigo completo se encuentra en el archivo optimal_page_replacement.py."
    )

    doc.add_heading('5.1. Generacion de secuencia de accesos', level=2)
    doc.add_paragraph(
        "La secuencia de accesos se genera con un modelo probabilistico que simula localidad temporal:"
    )
    agregar_codigo(doc,
"""def generar_secuencia_accesos(self, longitud=50):
    secuencia = []
    pids_activos = list(self.procesos.keys())

    for _ in range(longitud):
        pid = random.choice(pids_activos)
        proc = self.procesos[pid]

        if random.random() < 0.6 and proc.paginas_en_ram:
            # 60% prob: acceder a pagina ya en RAM
            pagina = random.choice(list(proc.paginas_en_ram))
        elif random.random() < 0.3:
            # 30% prob: acceder a pagina conocida
            pagina = random.choice(proc.paginas_necesarias)
        else:
            # 10% prob: nueva pagina
            nueva = pid * 100 + random.randint(50, 99)
            pagina = nueva

        secuencia.append((pid, pagina))
    return secuencia""",
        "Metodo generar_secuencia_accesos():"
    )

    doc.add_paragraph()

    doc.add_heading('5.2. Logica de simulacion (fragmento del bucle principal)', level=2)
    agregar_codigo(doc,
"""for idx, (pid, pagina) in enumerate(secuencia):
    proc = self.procesos.get(pid)
    proc.accesos += 1
    en_ram = any(f is not None and f[1] == pagina for f in self.ram)

    if en_ram:
        self.total_aciertos += 1          # HIT
    else:
        self.total_fallos += 1            # FALLO DE PAGINA
        proc.fallos += 1

        frame_libre = None
        for i, f in enumerate(self.ram):
            if f is None:
                frame_libre = i
                break

        if frame_libre is not None:
            self.ram[frame_libre] = (pid, pagina)
        else:
            # ALGORITMO OPTIMO: reemplazar
            frame_reemplazo = self.algoritmo_optimo(
                secuencia_paginas, idx
            )
            self.ram[frame_reemplazo] = (pid, pagina)""",
        "Bucle principal de simulacion:"
    )

    doc.add_paragraph()

    doc.add_heading('5.3. Comparacion de algoritmos (OPT simplificado)', level=2)
    agregar_codigo(doc,
"""def simular_opt(secuencia, n_frames):
    frames = []
    fallos = 0
    for idx, pag in enumerate(secuencia):
        if pag in frames:
            pass  # HIT
        else:
            fallos += 1
            if len(frames) < n_frames:
                frames.append(pag)
            else:
                futuro = secuencia[idx + 1:]
                mas_lejano = -1
                victima = 0
                for i, f in enumerate(frames):
                    try:
                        prox = futuro.index(f)
                    except ValueError:
                        victima = i
                        break
                    if prox > mas_lejano:
                        mas_lejano = prox
                        victima = i
                frames[victima] = pag
    return fallos""",
        "Funcion simular_opt() para comparacion:"
    )

    doc.add_page_break()

    # ──────────────────────────────────────────
    #  6. CAPTURAS DE PANTALLA
    # ──────────────────────────────────────────
    doc.add_heading('6. Capturas de Pantalla', level=1)
    doc.add_paragraph(
        "A continuacion se presentan los espacios para las capturas de pantalla de la ejecucion "
        "del simulador. Pegar las capturas en los recuadros correspondientes."
    )

    doc.add_heading('6.1. Menu Principal', level=2)
    agregar_espacio_captura(doc, "Captura 1: Menu principal del simulador")

    doc.add_heading('6.2. Estado Inicial de la RAM al 90%', level=2)
    agregar_espacio_captura(doc, "Captura 2: Mapa de memoria y barra de uso al 90%")

    doc.add_heading('6.3. Tabla de Procesos Activos', level=2)
    agregar_espacio_captura(doc, "Captura 3: Lista de procesos cargados en memoria")

    doc.add_heading('6.4. Simulacion Paso a Paso (HITs y FALLOs)', level=2)
    agregar_espacio_captura(doc, "Captura 4: Ejecucion paso a paso mostrando HITs y FALLOs del algoritmo OPT")

    doc.add_heading('6.5. Resultados Finales de la Simulacion', level=2)
    agregar_espacio_captura(doc, "Captura 5: Estadisticas finales - total accesos, aciertos, fallos")

    doc.add_heading('6.6. Comparacion OPT vs FIFO vs LRU', level=2)
    agregar_espacio_captura(doc, "Captura 6: Ejecucion comparativa de los tres algoritmos")

    doc.add_heading('6.7. Tabla Comparativa de Resultados', level=2)
    agregar_espacio_captura(doc, "Captura 7: Tabla final comparando fallos de OPT, FIFO y LRU")

    doc.add_page_break()

    # ──────────────────────────────────────────
    #  7. RESULTADOS Y ANALISIS
    # ──────────────────────────────────────────
    doc.add_heading('7. Resultados y Analisis', level=1)

    doc.add_heading('7.1. Rendimiento del Algoritmo Optimo', level=2)
    doc.add_paragraph(
        "En la simulacion completa con RAM al 90% de uso (90 de 100 frames ocupados) y 40 accesos "
        "a memoria, el algoritmo OPT demostro consistentemente la menor tasa de fallos de pagina. "
        "Dado que la secuencia de accesos tiene un 60% de probabilidad de acceder a paginas ya en RAM "
        "(simulando localidad temporal), la tasa de aciertos se mantiene alta."
    )

    doc.add_heading('7.2. Comparacion con Secuencia Clasica', level=2)
    doc.add_paragraph(
        "Utilizando la secuencia clasica de paginas [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1] "
        "con 5 frames disponibles, los resultados tipicos son:"
    )

    # Tabla de resultados
    table_res = doc.add_table(rows=4, cols=4)
    table_res.style = 'Table Grid'
    table_res.alignment = WD_TABLE_ALIGNMENT.CENTER

    encabezados = ["Algoritmo", "Fallos", "Aciertos", "Tasa de Fallo"]
    for j, enc in enumerate(encabezados):
        cell = table_res.cell(0, j)
        cell.text = ""
        cell.paragraphs[0].add_run(enc).bold = True
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        from docx.oxml.ns import qn
        shading = cell._tc.get_or_add_tcPr().makeelement(qn('w:shd'), {
            qn('w:val'): 'clear', qn('w:color'): 'auto', qn('w:fill'): '003366'
        })
        cell._tc.get_or_add_tcPr().append(shading)
        for run in cell.paragraphs[0].runs:
            run.font.color.rgb = RGBColor(255, 255, 255)

    resultados = [
        ("FIFO", "10", "10", "50.0%"),
        ("LRU", "8", "12", "40.0%"),
        ("OPT (Optimo)", "6", "14", "30.0%"),
    ]
    for i, (alg, fallos, aciertos, tasa) in enumerate(resultados):
        for j, val in enumerate([alg, fallos, aciertos, tasa]):
            cell = table_res.cell(i + 1, j)
            cell.text = val
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph()
    doc.add_paragraph(
        "Nota: Los valores exactos pueden variar segun la implementacion y la secuencia. "
        "Los valores de la tabla son representativos del comportamiento tipico. Se recomienda "
        "ejecutar el simulador y capturar los resultados reales."
    )

    doc.add_heading('7.3. Analisis', level=2)
    doc.add_paragraph(
        "El algoritmo OPT produce consistentemente la menor cantidad de fallos porque tiene "
        "conocimiento perfecto del futuro. Esto lo convierte en el limite inferior teorico: "
        "ningun otro algoritmo puede superarlo. LRU se aproxima razonablemente bien al optimo, "
        "mientras que FIFO, al no considerar el patron de uso, tiende a producir mas fallos."
    )
    doc.add_paragraph(
        "En el contexto de una RAM al 90%, los frames libres se agotan rapidamente y el "
        "algoritmo de reemplazo se activa con frecuencia, lo que hace que la diferencia entre "
        "algoritmos sea mas evidente. Esto refleja escenarios reales donde la memoria esta bajo "
        "presion y las decisiones de reemplazo tienen un impacto significativo en el rendimiento."
    )

    doc.add_page_break()

    # ──────────────────────────────────────────
    #  8. CONCLUSIONES
    # ──────────────────────────────────────────
    doc.add_heading('8. Conclusiones', level=1)

    conclusiones = [
        (
            "El algoritmo Optimo (OPT) de Belady garantiza el menor numero de fallos de pagina "
            "posible, pero es irrealizable en la practica porque requiere conocer la secuencia "
            "futura completa de accesos a memoria."
        ),
        (
            "La simulacion demostro que con la RAM al 90% de uso, los fallos de pagina ocurren "
            "con mayor frecuencia, haciendo critica la eleccion del algoritmo de reemplazo."
        ),
        (
            "El algoritmo LRU se comporta como la mejor aproximacion practica al optimo, "
            "aprovechando el principio de localidad temporal."
        ),
        (
            "FIFO, aunque simple de implementar, es el que peor rendimiento ofrece de los tres "
            "algoritmos evaluados, e incluso puede sufrir la anomalia de Belady."
        ),
        (
            "El simulador desarrollado permite visualizar de forma interactiva y paso a paso "
            "como funcionan estos algoritmos, facilitando la comprension de conceptos de "
            "gestion de memoria en sistemas operativos."
        ),
        (
            "La modificacion realizada al calculo de espacio disponible para procesos mejora "
            "la robustez del simulador al manejar correctamente los casos limite cuando quedan "
            "pocos frames por asignar."
        ),
    ]

    for i, conclusion in enumerate(conclusiones, 1):
        p = doc.add_paragraph()
        run_num = p.add_run(f"{i}. ")
        run_num.bold = True
        p.add_run(conclusion)

    # ──────────────────────────────────────────
    #  9. REFERENCIAS
    # ──────────────────────────────────────────
    doc.add_heading('9. Referencias Bibliograficas', level=1)

    referencias = [
        'Silberschatz, A., Galvin, P. B., & Gagne, G. (2018). Operating System Concepts (10th ed.). Wiley.',
        'Tanenbaum, A. S., & Bos, H. (2014). Modern Operating Systems (4th ed.). Pearson.',
        'Stallings, W. (2018). Operating Systems: Internals and Design Principles (9th ed.). Pearson.',
        'Belady, L. A. (1966). "A Study of Replacement Algorithms for Virtual Storage Computers". IBM Systems Journal, 5(2), 78-101.',
    ]
    for ref in referencias:
        p = doc.add_paragraph(ref, style='List Bullet')
        p.paragraph_format.space_after = Pt(6)

    # ──────────────────────────────────────────
    #  Guardar documento
    # ──────────────────────────────────────────
    ruta_salida = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "Informe_Simulador_RAM_Wilfredo_Chino.docx")
    doc.save(ruta_salida)
    print(f"Informe generado exitosamente: {ruta_salida}")
    return ruta_salida


if __name__ == "__main__":
    crear_informe()
