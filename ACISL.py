import threading

cupos = 10

def reservar():
    global cupos
    if cupos > 0:
        temp = cupos
        temp -= 1
        cupos = temp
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