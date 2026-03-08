import pyautogui
import random
import time
from datetime import datetime

def log(mensaje):
    """Muestra timestamp con el mensaje"""
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {mensaje}")

def presionar_secuencia_basica():
    """Presiona W, S, A, D manteniendo cada tecla presionada (compensado)"""
    # Secuencia compensada: W→S (adelante/atrás), A→D (izquierda/derecha)
    teclas = ['w', 's', 'a', 'd']
    log("Iniciando secuencia básica WASD compensada...")
    for tecla in teclas:
        duracion = random.uniform(1.5, 2.5)
        pyautogui.keyDown(tecla)
        log(f"  ↓ Manteniendo: {tecla.upper()} ({duracion:.2f}s)")
        time.sleep(duracion)
        pyautogui.keyUp(tecla)
        time.sleep(0.5)  # Pausa entre teclas

def presionar_patron_aleatorio():
    """Genera y presiona un patrón aleatorio largo de WASD"""
    teclas = ['w', 'a', 's', 'd']
    cantidad = random.randint(8, 15)  # Entre 8 y 15 pulsaciones
    patron = [random.choice(teclas) for _ in range(cantidad)]
    
    log(f"Patrón aleatorio LARGO ({cantidad} teclas): {'-'.join([t.upper() for t in patron])}")
    for tecla in patron:
        duracion = random.uniform(0.5, 1.2)  # Mantener cada tecla
        pyautogui.keyDown(tecla)
        time.sleep(duracion)
        pyautogui.keyUp(tecla)
        delay = random.uniform(0.2, 0.7)  # Delay aleatorio entre teclas
        time.sleep(delay)

def abrir_cerrar_inventario():
    """Abre el inventario con Tab, espera, y lo cierra"""
    log("Abriendo inventario (Tab)...")
    pyautogui.press('tab')
    tiempo_abierto = random.uniform(1.0, 2.0)
    time.sleep(tiempo_abierto)
    log(f"Cerrando inventario (Tab) después de {tiempo_abierto:.2f}s")
    pyautogui.press('tab')
    time.sleep(0.5)

def main():
    log("=== ANTI-AFK SCRIPT ===")
    log("Cambia a la ventana del juego. Iniciando en 5 segundos...")
    time.sleep(5)
    log("¡INICIADO! Presiona Ctrl+C para detener.\n")
    
    try:
        while True:
            # Secuencia básica inicial
            presionar_secuencia_basica()
            
            # Intervalo aleatorio entre 40 y 80 segundos
            intervalo_actual = random.randint(40, 80)
            log(f"\nEsperando {intervalo_actual} segundos hasta próximo patrón...\n")
            time.sleep(intervalo_actual)
            
            # Patrón aleatorio largo
            presionar_patron_aleatorio()
            
            # Abrir y cerrar inventario
            log("")
            abrir_cerrar_inventario()
            
            log("")
            
    except KeyboardInterrupt:
        log("\n\n=== Script detenido por el usuario ===")

if __name__ == "__main__":
    # Configuración de pyautogui
    pyautogui.FAILSAFE = True  # Mover mouse a esquina superior izquierda para emergencia
    main()
