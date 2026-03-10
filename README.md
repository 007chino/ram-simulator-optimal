# Simulador de Memoria RAM - Algoritmo Optimo de Reemplazo de Paginas

Simulador interactivo que reproduce el comportamiento de la memoria RAM al **90% de uso** con multiples procesos, implementando el **Algoritmo Optimo (Belady)** para el reemplazo de paginas.

## Descripcion

Este proyecto simula el manejo de memoria virtual de un sistema operativo. Cuando la RAM esta casi llena y un proceso necesita cargar una nueva pagina que no esta en memoria, ocurre un **fallo de pagina** y el sistema debe decidir que pagina existente reemplazar.

El **Algoritmo Optimo (OPT)** de Belady selecciona la pagina que **no sera utilizada por mas tiempo en el futuro**, garantizando el menor numero posible de fallos de pagina. Es un algoritmo teorico (requiere conocer el futuro) que sirve como referencia para evaluar algoritmos reales.

## Caracteristicas

- Simulacion de RAM con 100 frames al 90% de ocupacion
- Mas de 30 procesos simulados con nombres reales (chrome.exe, vscode.exe, etc.)
- Visualizacion con mapa de memoria en colores
- Barra de uso de RAM en tiempo real
- Tabla de procesos con estadisticas por proceso
- Ejecucion paso a paso animada mostrando HITs y FALLOs
- Comparacion directa entre algoritmos OPT, FIFO y LRU

## Requisitos

- Python 3.6 o superior
- Terminal con soporte para colores ANSI (Windows Terminal, PowerShell, CMD, bash)

No requiere dependencias externas. Solo usa modulos de la biblioteca estandar (`random`, `time`, `os`).

## Ejecucion

```bash
python optimal_page_replacement.py
```

## Modos de Uso

### 1. Simulacion Completa
Simula una RAM de 100 frames ocupada al 90% con ~30 procesos. Ejecuta 40 accesos a memoria paso a paso, mostrando como el algoritmo OPT decide que pagina reemplazar en cada fallo.

### 2. Comparacion OPT vs FIFO vs LRU
Ejecuta los tres algoritmos sobre la misma secuencia clasica de paginas `[7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]` con 5 frames, mostrando paso a paso cada algoritmo y comparando los resultados finales.

### 3. Simulacion Personalizada
Permite configurar:
- Numero de frames de RAM
- Porcentaje de uso inicial
- Cantidad de accesos a simular
- Velocidad de la animacion

## Algoritmos Implementados

| Algoritmo | Estrategia | Tipo |
|-----------|-----------|------|
| **OPT (Belady)** | Reemplaza la pagina que no se usara por mas tiempo | Teorico (optimo) |
| **FIFO** | Reemplaza la pagina que llego primero | Real |
| **LRU** | Reemplaza la pagina menos recientemente usada | Real |

## Estructura del Proyecto

```
ram-simulator-optimal/
├── optimal_page_replacement.py   # Aplicacion principal
├── README.md                     # Este archivo
├── LICENSE                       # Licencia MIT
└── .gitignore                    # Archivos ignorados por git
```

## Conceptos Clave

- **Frame**: Unidad de memoria fisica en la RAM
- **Pagina**: Unidad de memoria virtual asignada a un proceso
- **Fallo de pagina (Page Fault)**: Ocurre cuando un proceso necesita una pagina que no esta en RAM
- **HIT**: La pagina solicitada ya esta cargada en RAM
- **Algoritmo OPT**: Selecciona la victima mirando la secuencia futura de accesos

## Licencia

MIT License
