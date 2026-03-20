import threading
import time

sem = threading.Semaphore(2)

def imprimir(nombre):

    sem.acquire()

    print(nombre, "esta imprimiendo")

    time.sleep(3)

    print(nombre, "termino")

    sem.release()

for i in range(5):

    threading.Thread(
        target=imprimir,
        args=(f"Usuario (i)",)
    ).start()