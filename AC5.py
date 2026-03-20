import threading

asientos = 10
lock = threading.Lock()

def reservar():
    global asientos

    with lock:
        if asientos > 0:
            print(f"Asiento super reservado :D, quedan {asientos - 1} asientos disponibles")
            asientos -= 1
        else:
            print("Ya no hay asientos disponibles")

for i in range(11):
    threading.Thread(target=reservar).start()

