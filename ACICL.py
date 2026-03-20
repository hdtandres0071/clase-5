import threading

cupos = 10
lock = threading.Lock()

def reservar():
    global cupos
    with lock:
        if cupos > 0:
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