import threading
import time

def tarea(nombre, segundos):
    time.sleep(segundos)
    print(f"inicia hilo {nombre} termina hilo")

h1 = threading.Thread(target=tarea, args=("ALPHA", 2))
h2 = threading.Thread(target=tarea, args=("BETHA", 1))

h1.start()
h2.start()

h1.join()
h2.join()
