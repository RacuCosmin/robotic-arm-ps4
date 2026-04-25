import pygame
from pyfirmata import Arduino, SERVO, util
import time

# --- CONFIGURARE ---

PORT = 'COM3'  # Schimba daca e necesar (ex: COM4, COM5)

PIN_BAZA   = 9
PIN_UMAR   = 10
PIN_COT    = 11
PIN_CLESTE = 6

START_BAZA   = 90
START_UMAR   = 180
START_COT    = 180
START_CLESTE = 90

LIMITE = {
    "BAZA":   (0,   180),
    "UMAR":   (70,  180),
    "COT":    (100, 180),
    "CLESTE": (90,  180),
}

VITEZA_MISCARE = 1  # grade per pas

# --- CONECTARE ARDUINO ---

print(f"Conectare la {PORT}...")
try:
    board = Arduino(PORT)
    print("Arduino conectat! Astept 2 secunde pentru stabilizare...")
    time.sleep(2)

    it = util.Iterator(board)
    it.start()

    print("\n--- INITIALIZARE CONTROLATA (SOFT START) ---")
    for pin, start in [
        (PIN_BAZA,   START_BAZA),
        (PIN_UMAR,   START_UMAR),
        (PIN_COT,    START_COT),
        (PIN_CLESTE, START_CLESTE),
    ]:
        board.digital[pin].mode = SERVO
        board.digital[pin].write(start)
        time.sleep(0.5)

    print("Motoare pornite pe pozitia de start!\n")

except Exception as e:
    print(f"Eroare la conectare Arduino: {e}")
    print("Verifica portul si conexiunea USB!")
    exit()

# --- INITIALIZARE CONTROLLER ---

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("EROARE: Nu am gasit niciun controller conectat!")
    board.exit()
    exit()

joystick = pygame.joystick.Joystick(0)
joystick.init()

print(f"Controller detectat: {joystick.get_name()}")
print("=" * 45)
print("INSTRUCTIUNI:")
print("  [X]         - Schimba motorul activ")
print("  [D-Pad SUS / DREAPTA] - Creste unghiul")
print("  [D-Pad JOS / STANGA]  - Scade unghiul")
print("  [Ctrl+C]    - Oprire")
print("=" * 45 + "\n")

# --- STARE ---

moduri = ["BAZA", "UMAR", "COT", "CLESTE"]
index_mod = 0
motor_curent = moduri[index_mod]

unghiuri = {
    "BAZA":   START_BAZA,
    "UMAR":   START_UMAR,
    "COT":    START_COT,
    "CLESTE": START_CLESTE,
}

PIN_MAP = {
    "BAZA":   PIN_BAZA,
    "UMAR":   PIN_UMAR,
    "COT":    PIN_COT,
    "CLESTE": PIN_CLESTE,
}

print(f"[*] Motor activ: >> {motor_curent} <<")

# --- BUCLA PRINCIPALA ---

running = True
try:
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.JOYBUTTONDOWN:
                if event.button == 0:  # butonul X pe PS4
                    index_mod = (index_mod + 1) % len(moduri)
                    motor_curent = moduri[index_mod]
                    print(f"[*] Motor activ: >> {motor_curent} << (unghi curent: {unghiuri[motor_curent]}°)")

        # Citire D-Pad
        dir_x, dir_y = 0, 0
        if joystick.get_numhats() > 0:
            dir_x, dir_y = joystick.get_hat(0)
        elif joystick.get_numbuttons() >= 15:
            if joystick.get_button(11): dir_y =  1
            if joystick.get_button(12): dir_y = -1
            if joystick.get_button(14): dir_x =  1
            if joystick.get_button(13): dir_x = -1

        if dir_x != 0 or dir_y != 0:
            if dir_x == 1 or dir_y == 1:
                schimbare = VITEZA_MISCARE
            else:
                schimbare = -VITEZA_MISCARE

            nou_unghi = unghiuri[motor_curent] + schimbare
            min_lim, max_lim = LIMITE[motor_curent]
            nou_unghi = max(min_lim, min(max_lim, nou_unghi))

            if unghiuri[motor_curent] != nou_unghi:
                unghiuri[motor_curent] = nou_unghi
                board.digital[PIN_MAP[motor_curent]].write(nou_unghi)

        time.sleep(0.015)

except KeyboardInterrupt:
    print("\nOprire din tastatura...")
finally:
    board.exit()
    pygame.quit()
    print("Sistem oprit si deconectat.")
