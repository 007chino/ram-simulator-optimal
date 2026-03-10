"""
Simulador de Memoria RAM al 90% con Algoritmo Óptimo de Reemplazo de Páginas
=============================================================================
Simula una RAM con alta ocupación y aplica el algoritmo OPT (Belady)
para decidir qué página reemplazar cuando ocurre un fallo de página.
"""

import random
import time
import os

# ─────────────────────────────────────────────
#  Colores ANSI para la terminal
# ─────────────────────────────────────────────
class Color:
    RESET   = "\033[0m"
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    BG_RED  = "\033[41m"
    BG_GREEN= "\033[42m"
    BG_BLUE = "\033[44m"
    BG_YELLOW="\033[43m"


# ─────────────────────────────────────────────
#  Clase Proceso
# ─────────────────────────────────────────────
class Proceso:
    def __init__(self, pid, nombre, paginas_necesarias):
        self.pid = pid
        self.nombre = nombre
        self.paginas_necesarias = paginas_necesarias  # lista de páginas que usará
        self.paginas_en_ram = set()
        self.fallos = 0
        self.accesos = 0

    def __repr__(self):
        return f"PID {self.pid:>3} | {self.nombre:<20} | Págs: {self.paginas_necesarias} | Fallos: {self.fallos}"


# ─────────────────────────────────────────────
#  Simulador de RAM
# ─────────────────────────────────────────────
class SimuladorRAM:
    def __init__(self, total_frames=100, uso_objetivo=0.90):
        self.total_frames = total_frames
        self.uso_objetivo = uso_objetivo
        self.frames_ocupados = int(total_frames * uso_objetivo)
        self.frames_libres = total_frames - self.frames_ocupados

        # Cada frame: (pid, página) o None
        self.ram = [None] * total_frames
        self.procesos = {}
        self.historial = []
        self.total_fallos = 0
        self.total_aciertos = 0

    def crear_procesos_iniciales(self):
        """Crea procesos que llenan la RAM al 90%."""
        nombres_procesos = [
            "chrome.exe", "vscode.exe", "explorer.exe", "spotify.exe",
            "discord.exe", "steam.exe", "python.exe", "node.exe",
            "svchost.exe", "system.exe", "dwm.exe", "taskmgr.exe",
            "winlogon.exe", "csrss.exe", "lsass.exe", "RuntimeBroker",
            "SearchHost.exe", "OneDrive.exe", "Teams.exe", "outlook.exe",
            "firefox.exe", "docker.exe", "wsl.exe", "powershell.exe",
            "cmd.exe", "git.exe", "java.exe", "mysqld.exe",
            "nginx.exe", "redis-server", "postgres.exe", "mongod.exe",
        ]

        frame_idx = 0
        pid = 1

        while frame_idx < self.frames_ocupados and pid <= len(nombres_procesos):
            # Cada proceso ocupa entre 2 y 8 frames
            espacio_disponible = self.frames_ocupados - frame_idx
            if espacio_disponible < 2:
                n_paginas = espacio_disponible
            else:
                n_paginas = random.randint(2, min(8, espacio_disponible))
            if n_paginas <= 0:
                break

            nombre = nombres_procesos[(pid - 1) % len(nombres_procesos)]
            paginas = list(range(pid * 100, pid * 100 + n_paginas))
            proceso = Proceso(pid, nombre, paginas)

            for pag in paginas:
                if frame_idx < self.frames_ocupados:
                    self.ram[frame_idx] = (pid, pag)
                    proceso.paginas_en_ram.add(pag)
                    frame_idx += 1

            self.procesos[pid] = proceso
            pid += 1

        # Llenar cualquier frame restante del 90%
        while frame_idx < self.frames_ocupados:
            self.ram[frame_idx] = (0, 9999 + frame_idx)
            frame_idx += 1

    def mostrar_estado_ram(self):
        """Muestra el estado visual de la RAM."""
        usados = sum(1 for f in self.ram if f is not None)
        porcentaje = (usados / self.total_frames) * 100

        print(f"\n{Color.BOLD}{'='*70}")
        print(f"  ESTADO DE LA MEMORIA RAM")
        print(f"{'='*70}{Color.RESET}")

        # Barra de uso
        barra_len = 50
        lleno = int((porcentaje / 100) * barra_len)
        vacio = barra_len - lleno

        if porcentaje >= 90:
            color_barra = Color.RED
        elif porcentaje >= 70:
            color_barra = Color.YELLOW
        else:
            color_barra = Color.GREEN

        barra = f"{color_barra}{'█' * lleno}{Color.DIM}{'░' * vacio}{Color.RESET}"
        print(f"\n  Uso: [{barra}] {color_barra}{porcentaje:.1f}%{Color.RESET}")
        print(f"  Frames: {Color.CYAN}{usados}{Color.RESET}/{self.total_frames} "
              f"({Color.GREEN}{self.total_frames - usados} libres{Color.RESET})")

        # Mapa de memoria visual (cada char = 1 frame)
        print(f"\n  {Color.BOLD}Mapa de Memoria (cada bloque = 1 frame):{Color.RESET}")
        print(f"  ", end="")
        for i, frame in enumerate(self.ram):
            if i > 0 and i % 50 == 0:
                print(f"\n  ", end="")
            if frame is not None:
                # Color según PID
                colores = [Color.RED, Color.GREEN, Color.YELLOW, Color.BLUE,
                           Color.MAGENTA, Color.CYAN]
                c = colores[frame[0] % len(colores)] if frame[0] > 0 else Color.DIM
                print(f"{c}█{Color.RESET}", end="")
            else:
                print(f"{Color.DIM}░{Color.RESET}", end="")
        print()

    def mostrar_procesos(self):
        """Muestra la tabla de procesos activos."""
        print(f"\n{Color.BOLD}{'='*70}")
        print(f"  PROCESOS EN MEMORIA ({len(self.procesos)} activos)")
        print(f"{'='*70}{Color.RESET}")
        print(f"  {'PID':<6}{'Proceso':<22}{'Págs RAM':<12}{'Fallos':<10}{'Accesos':<10}{'% Fallo'}")
        print(f"  {'-'*64}")

        for pid, proc in sorted(self.procesos.items()):
            pags_en_ram = len(proc.paginas_en_ram)
            tasa_fallo = (proc.fallos / proc.accesos * 100) if proc.accesos > 0 else 0
            color = Color.RED if tasa_fallo > 50 else (Color.YELLOW if tasa_fallo > 20 else Color.GREEN)

            print(f"  {Color.CYAN}{pid:<6}{Color.RESET}"
                  f"{proc.nombre:<22}"
                  f"{pags_en_ram:<12}"
                  f"{color}{proc.fallos:<10}{Color.RESET}"
                  f"{proc.accesos:<10}"
                  f"{color}{tasa_fallo:>5.1f}%{Color.RESET}")

    def algoritmo_optimo(self, secuencia_futura, indice_actual):
        """
        Algoritmo Óptimo (Belady): reemplaza la página que no se usará
        por más tiempo en el futuro.

        Retorna el índice del frame a reemplazar.
        """
        futuro = secuencia_futura[indice_actual + 1:]
        mas_lejano_idx = -1
        frame_a_reemplazar = 0

        for i, frame in enumerate(self.ram):
            if frame is None:
                continue

            _, pagina = frame

            # Buscar cuándo se usará esta página en el futuro
            try:
                prox_uso = futuro.index(pagina)
            except ValueError:
                # Esta página nunca se vuelve a usar -> candidata ideal
                return i

            if prox_uso > mas_lejano_idx:
                mas_lejano_idx = prox_uso
                frame_a_reemplazar = i

        return frame_a_reemplazar

    def generar_secuencia_accesos(self, longitud=50):
        """Genera una secuencia realista de accesos a páginas."""
        secuencia = []
        pids_activos = list(self.procesos.keys())

        for _ in range(longitud):
            pid = random.choice(pids_activos)
            proc = self.procesos[pid]

            if random.random() < 0.6 and proc.paginas_en_ram:
                # 60% prob: acceder a página ya en RAM (localidad temporal)
                pagina = random.choice(list(proc.paginas_en_ram))
            elif random.random() < 0.3:
                # 30% prob: acceder a página conocida del proceso
                pagina = random.choice(proc.paginas_necesarias)
            else:
                # 10% prob: nueva página (simula carga de datos nuevos)
                nueva = pid * 100 + random.randint(50, 99)
                pagina = nueva
                if nueva not in proc.paginas_necesarias:
                    proc.paginas_necesarias.append(nueva)

            secuencia.append((pid, pagina))

        return secuencia

    def ejecutar_simulacion(self, n_accesos=40, velocidad=0.5):
        """Ejecuta la simulación principal."""
        self.crear_procesos_iniciales()

        limpiar_pantalla()
        print(f"{Color.BOLD}{Color.CYAN}")
        print("  ╔══════════════════════════════════════════════════════════╗")
        print("  ║  SIMULADOR DE RAM - ALGORITMO ÓPTIMO (BELADY)          ║")
        print("  ║  Reemplazo de Páginas con Memoria al 90%               ║")
        print("  ╚══════════════════════════════════════════════════════════╝")
        print(f"{Color.RESET}")

        self.mostrar_estado_ram()
        self.mostrar_procesos()

        input(f"\n  {Color.YELLOW}Presiona ENTER para iniciar la simulación...{Color.RESET}")

        # Generar secuencia de accesos futuros
        secuencia = self.generar_secuencia_accesos(n_accesos)
        secuencia_paginas = [pag for _, pag in secuencia]

        print(f"\n{Color.BOLD}{'='*70}")
        print(f"  SIMULACIÓN DE ACCESOS A MEMORIA ({n_accesos} accesos)")
        print(f"{'='*70}{Color.RESET}")
        print(f"\n  Secuencia futura de páginas (primeras 20):")
        print(f"  {Color.DIM}{secuencia_paginas[:20]}...{Color.RESET}\n")

        input(f"  {Color.YELLOW}Presiona ENTER para ejecutar paso a paso...{Color.RESET}\n")

        for idx, (pid, pagina) in enumerate(secuencia):
            proc = self.procesos.get(pid)
            if not proc:
                continue

            proc.accesos += 1
            en_ram = any(f is not None and f[1] == pagina for f in self.ram)

            print(f"  {Color.BOLD}Paso {idx+1:>3}/{n_accesos}{Color.RESET} | "
                  f"PID {Color.CYAN}{pid}{Color.RESET} ({proc.nombre}) "
                  f"solicita página {Color.YELLOW}{pagina}{Color.RESET}", end="")

            if en_ram:
                # ── HIT ──
                self.total_aciertos += 1
                print(f"  -> {Color.GREEN}{Color.BOLD}[HIT]{Color.RESET} Página en RAM")
            else:
                # ── FALLO DE PÁGINA ──
                self.total_fallos += 1
                proc.fallos += 1

                # Buscar frame libre
                frame_libre = None
                for i, f in enumerate(self.ram):
                    if f is None:
                        frame_libre = i
                        break

                if frame_libre is not None:
                    self.ram[frame_libre] = (pid, pagina)
                    proc.paginas_en_ram.add(pagina)
                    print(f"  -> {Color.RED}{Color.BOLD}[FALLO]{Color.RESET} "
                          f"Cargada en frame libre [{frame_libre}]")
                else:
                    # ── ALGORITMO ÓPTIMO ──
                    frame_reemplazo = self.algoritmo_optimo(secuencia_paginas, idx)
                    viejo_pid, vieja_pag = self.ram[frame_reemplazo]

                    # Quitar página vieja del proceso anterior
                    if viejo_pid in self.procesos:
                        self.procesos[viejo_pid].paginas_en_ram.discard(vieja_pag)

                    print(f"  -> {Color.RED}{Color.BOLD}[FALLO]{Color.RESET} "
                          f"{Color.MAGENTA}OPT reemplaza{Color.RESET} "
                          f"pág {vieja_pag} (PID {viejo_pid}) en frame [{frame_reemplazo}]")

                    # Colocar nueva página
                    self.ram[frame_reemplazo] = (pid, pagina)
                    proc.paginas_en_ram.add(pagina)

            # Mostrar mini-barra de progreso
            if (idx + 1) % 10 == 0:
                usados = sum(1 for f in self.ram if f is not None)
                porcentaje = (usados / self.total_frames) * 100
                tasa_fallo = (self.total_fallos / (idx + 1)) * 100
                print(f"\n  {Color.DIM}--- RAM: {porcentaje:.0f}% | "
                      f"Fallos: {self.total_fallos} | "
                      f"Aciertos: {self.total_aciertos} | "
                      f"Tasa de fallo: {tasa_fallo:.1f}% ---{Color.RESET}\n")

            time.sleep(velocidad)

        # ── Resultados Finales ──
        self.mostrar_resultados_finales(n_accesos)
        self.mostrar_estado_ram()
        self.mostrar_procesos()

    def mostrar_resultados_finales(self, n_accesos):
        """Muestra estadísticas finales de la simulación."""
        tasa_fallo = (self.total_fallos / n_accesos) * 100
        tasa_acierto = (self.total_aciertos / n_accesos) * 100

        print(f"\n{Color.BOLD}{'='*70}")
        print(f"  RESULTADOS FINALES - ALGORITMO ÓPTIMO (BELADY)")
        print(f"{'='*70}{Color.RESET}")
        print(f"""
  {Color.CYAN}Total de accesos:      {Color.WHITE}{n_accesos}{Color.RESET}
  {Color.GREEN}Aciertos (hits):       {Color.WHITE}{self.total_aciertos}{Color.RESET} ({tasa_acierto:.1f}%)
  {Color.RED}Fallos de página:      {Color.WHITE}{self.total_fallos}{Color.RESET} ({tasa_fallo:.1f}%)
  {Color.YELLOW}Frames totales:        {Color.WHITE}{self.total_frames}{Color.RESET}
  {Color.YELLOW}Frames ocupados (90%): {Color.WHITE}{self.frames_ocupados}{Color.RESET}
  {Color.MAGENTA}Procesos activos:      {Color.WHITE}{len(self.procesos)}{Color.RESET}

  {Color.BOLD}Nota:{Color.RESET} El algoritmo OPT es teóricamente {Color.GREEN}óptimo{Color.RESET} porque
  conoce el futuro. Ningún otro algoritmo puede producir menos
  fallos de página. Se usa como referencia para evaluar algoritmos
  reales como LRU, FIFO y Clock.
        """)


# ─────────────────────────────────────────────
#  Comparación con FIFO y LRU
# ─────────────────────────────────────────────
def comparar_algoritmos():
    """Compara OPT vs FIFO vs LRU con la misma secuencia."""
    print(f"\n{Color.BOLD}{Color.CYAN}")
    print("  ╔══════════════════════════════════════════════════════════╗")
    print("  ║  COMPARACIÓN: OPT vs FIFO vs LRU                       ║")
    print("  ╚══════════════════════════════════════════════════════════╝")
    print(f"{Color.RESET}")

    n_frames = 5
    # Secuencia de referencia clásica
    secuencia = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]

    print(f"  Frames disponibles: {Color.YELLOW}{n_frames}{Color.RESET}")
    print(f"  Secuencia de páginas: {Color.CYAN}{secuencia}{Color.RESET}\n")

    # ── FIFO ──
    fifo_fallos = simular_fifo(secuencia, n_frames)

    # ── LRU ──
    lru_fallos = simular_lru(secuencia, n_frames)

    # ── OPT ──
    opt_fallos = simular_opt(secuencia, n_frames)

    # Resultados
    print(f"\n  {Color.BOLD}{'─'*50}")
    print(f"  RESULTADOS DE COMPARACIÓN")
    print(f"  {'─'*50}{Color.RESET}")
    print(f"  {'Algoritmo':<15}{'Fallos':<12}{'Aciertos':<12}{'Tasa Fallo'}")
    print(f"  {'─'*50}")

    for nombre, fallos in [("FIFO", fifo_fallos), ("LRU", lru_fallos), ("OPT (Óptimo)", opt_fallos)]:
        aciertos = len(secuencia) - fallos
        tasa = (fallos / len(secuencia)) * 100
        color = Color.GREEN if nombre.startswith("OPT") else Color.YELLOW
        print(f"  {color}{nombre:<15}{Color.RESET}{fallos:<12}{aciertos:<12}{tasa:.1f}%")

    print(f"\n  {Color.GREEN}OPT siempre produce la menor cantidad de fallos.{Color.RESET}")
    print(f"  {Color.DIM}Es el límite inferior teórico (algoritmo de Belady).{Color.RESET}\n")


def simular_fifo(secuencia, n_frames):
    """Simulación FIFO."""
    frames = []
    fallos = 0
    print(f"  {Color.BOLD}FIFO:{Color.RESET}")
    for pag in secuencia:
        if pag in frames:
            print(f"    Pág {pag}: {Color.GREEN}HIT {Color.RESET} frames={frames}")
        else:
            fallos += 1
            if len(frames) < n_frames:
                frames.append(pag)
            else:
                sacada = frames.pop(0)
                frames.append(pag)
                print(f"    Pág {pag}: {Color.RED}FALLO{Color.RESET} reemplaza {sacada} -> frames={frames}")
                continue
            print(f"    Pág {pag}: {Color.RED}FALLO{Color.RESET} cargada     -> frames={frames}")
    print(f"    Total fallos FIFO: {Color.RED}{fallos}{Color.RESET}\n")
    return fallos


def simular_lru(secuencia, n_frames):
    """Simulación LRU (Least Recently Used)."""
    frames = []
    fallos = 0
    print(f"  {Color.BOLD}LRU:{Color.RESET}")
    for pag in secuencia:
        if pag in frames:
            frames.remove(pag)
            frames.append(pag)
            print(f"    Pág {pag}: {Color.GREEN}HIT {Color.RESET} frames={frames}")
        else:
            fallos += 1
            if len(frames) < n_frames:
                frames.append(pag)
            else:
                sacada = frames.pop(0)
                frames.append(pag)
                print(f"    Pág {pag}: {Color.RED}FALLO{Color.RESET} reemplaza {sacada} -> frames={frames}")
                continue
            print(f"    Pág {pag}: {Color.RED}FALLO{Color.RESET} cargada     -> frames={frames}")
    print(f"    Total fallos LRU: {Color.RED}{fallos}{Color.RESET}\n")
    return fallos


def simular_opt(secuencia, n_frames):
    """Simulación OPT (Óptimo / Belady)."""
    frames = []
    fallos = 0
    print(f"  {Color.BOLD}OPT (Óptimo):{Color.RESET}")
    for idx, pag in enumerate(secuencia):
        if pag in frames:
            print(f"    Pág {pag}: {Color.GREEN}HIT {Color.RESET} frames={frames}")
        else:
            fallos += 1
            if len(frames) < n_frames:
                frames.append(pag)
                print(f"    Pág {pag}: {Color.RED}FALLO{Color.RESET} cargada     -> frames={frames}")
            else:
                # Encontrar la página que se usará más tarde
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

                sacada = frames[victima]
                frames[victima] = pag
                print(f"    Pág {pag}: {Color.RED}FALLO{Color.RESET} reemplaza {sacada} -> frames={frames}")
    print(f"    Total fallos OPT: {Color.GREEN}{fallos}{Color.RESET}\n")
    return fallos


# ─────────────────────────────────────────────
#  Utilidades
# ─────────────────────────────────────────────
def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')


def menu_principal():
    """Menú principal de la aplicación."""
    while True:
        limpiar_pantalla()
        print(f"{Color.BOLD}{Color.CYAN}")
        print("  ╔══════════════════════════════════════════════════════════╗")
        print("  ║     SIMULADOR DE MEMORIA RAM                           ║")
        print("  ║     Algoritmo Óptimo de Reemplazo de Páginas           ║")
        print("  ╚══════════════════════════════════════════════════════════╝")
        print(f"{Color.RESET}")
        print(f"  {Color.YELLOW}1.{Color.RESET} Simulación completa (RAM al 90%, muchos procesos)")
        print(f"  {Color.YELLOW}2.{Color.RESET} Comparar OPT vs FIFO vs LRU (secuencia clásica)")
        print(f"  {Color.YELLOW}3.{Color.RESET} Simulación personalizada")
        print(f"  {Color.YELLOW}0.{Color.RESET} Salir")
        print()

        opcion = input(f"  {Color.CYAN}Selecciona una opción: {Color.RESET}")

        if opcion == "1":
            limpiar_pantalla()
            sim = SimuladorRAM(total_frames=100, uso_objetivo=0.90)
            sim.ejecutar_simulacion(n_accesos=40, velocidad=0.3)
            input(f"\n  {Color.YELLOW}Presiona ENTER para volver al menú...{Color.RESET}")

        elif opcion == "2":
            limpiar_pantalla()
            comparar_algoritmos()
            input(f"\n  {Color.YELLOW}Presiona ENTER para volver al menú...{Color.RESET}")

        elif opcion == "3":
            limpiar_pantalla()
            try:
                frames = int(input(f"  {Color.CYAN}Número de frames de RAM (ej: 50): {Color.RESET}") or 50)
                uso = float(input(f"  {Color.CYAN}Porcentaje de uso (0.0-1.0, ej: 0.90): {Color.RESET}") or 0.90)
                accesos = int(input(f"  {Color.CYAN}Número de accesos a simular (ej: 30): {Color.RESET}") or 30)
                vel = float(input(f"  {Color.CYAN}Velocidad (seg entre pasos, ej: 0.3): {Color.RESET}") or 0.3)
            except ValueError:
                frames, uso, accesos, vel = 50, 0.90, 30, 0.3

            limpiar_pantalla()
            sim = SimuladorRAM(total_frames=frames, uso_objetivo=uso)
            sim.ejecutar_simulacion(n_accesos=accesos, velocidad=vel)
            input(f"\n  {Color.YELLOW}Presiona ENTER para volver al menú...{Color.RESET}")

        elif opcion == "0":
            print(f"\n  {Color.GREEN}¡Hasta luego!{Color.RESET}\n")
            break
        else:
            print(f"  {Color.RED}Opción no válida{Color.RESET}")
            time.sleep(1)


# ─────────────────────────────────────────────
#  Punto de entrada
# ─────────────────────────────────────────────
if __name__ == "__main__":
    menu_principal()
