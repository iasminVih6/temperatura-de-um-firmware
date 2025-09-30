import random
import time
import matplotlib.pyplot as plt

def ler_sensor():
    return random.randint(20, 50)




def firmware(temperatura):
    if temperatura > 40:
        return f"[ALERTA!] {temperatura}°C! Ativar resfriamento"
    elif temperatura < 25:
        return f"[INFORMAÇÃO] {temperatura}°C! Ativar aquecimento"
    else:
        return f"[OK] {temperatura}°C! dentro do normal"


leituras = []
tempos = []

plt.ion()
fig, ax = plt.subplots()
ax.set_xlabel("Tempo (s)")
ax.set_ylabel("Temperatura (°C)")
ax.set_title("Monitoramento de temperatura")



for t in range(20):
    temp = ler_sensor()
    msg = firmware(temp)
    print(msg)


leituras.append(temp)
tempos.append(t)

ax.clear()
ax.plot(tempos, leituras, marker="o", color="blue", label="Temperatura")
ax.axhline(40, color="red", linestyle="--", label="Limite superior")
ax.axhline(25, color="orange", linestyle="--", label="Limite inferior")
ax.set_xlabel("Tempo (s)")
ax.set_ylabel("Temperatura (°C)")
ax.set_title("Monitoramento de temperatura")
ax.legend()


plt.pause(1) 

plt.ioff()
plt.show()