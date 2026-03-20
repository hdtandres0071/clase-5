import threading
import time

cupos = 10
semaforo = threading.Semaphore(3)

def reservar():
    global cupos
    
    with semaforo:
        if cupos > 0:
            print("Usuario entrando a reservar...")
            time.sleep(0.1)  # simula proceso
            
            cupos -= 1
            print(f"Reserva hecha, quedan {cupos}")
        else:
            print("Sin cupos")

hilos = []

for i in range(50):
    t = threading.Thread(target=reservar)
    hilos.append(t)
    t.start()

for t in hilos:
    t.join()

print("Cupos finales:", cupos)