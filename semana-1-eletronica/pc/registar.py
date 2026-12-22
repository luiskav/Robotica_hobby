"""Lê o alarme pelo cabo USB, guarda em SQLite e mostra o gráfico ao vivo.

Uso:
    python registar.py --listar          mostra as portas
    python registar.py COM5              Windows
    python registar.py /dev/ttyUSB0      Linux
    python registar.py --demo            sem ESP32, com dados inventados
"""
import argparse
import math
import sqlite3
import time
from collections import deque
from datetime import datetime


def interpretar(linha):
    """'1234,56.7,1' -> (1234, 56.7, 1). Devolve None se não for uma leitura."""
    partes = linha.strip().split(",")
    if len(partes) != 3:
        return None
    try:
        distancia = float(partes[1]) if partes[1] else None
        return int(partes[0]), distancia, int(partes[2])
    except ValueError:
        return None


def abrir_bd(caminho):
    bd = sqlite3.connect(caminho)
    bd.execute("""CREATE TABLE IF NOT EXISTS leituras (
        sessao TEXT, tempo_ms INTEGER, distancia_cm REAL, alarme INTEGER)""")
    return bd


def linhas_demo():
    inicio = time.time()
    while True:
        t = time.time() - inicio
        d = 80 + 50 * math.sin(t)
        yield "{},{:.1f},{}".format(int(t * 1000), d, int(d < 50))
        time.sleep(0.1)


def linhas_serie(porta):
    import serial
    with serial.Serial(porta, 115200, timeout=1) as ligacao:
        # Ctrl+C e Ctrl+D reiniciam o MicroPython, que arranca o main.py.
        ligacao.write(b"\x03\x03\x04")
        while True:
            yield ligacao.readline().decode("utf-8", "ignore")


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("porta", nargs="?")
    p.add_argument("--listar", action="store_true")
    p.add_argument("--demo", action="store_true")
    p.add_argument("--bd", default="leituras.db")
    p.add_argument("--segundos", type=float, help="pára sozinho ao fim deste tempo")
    p.add_argument("--guardar", help="grava o gráfico final nesta imagem")
    a = p.parse_args()

    if a.listar:
        from serial.tools import list_ports
        for porta in list_ports.comports():
            print(porta.device, "-", porta.description)
        return
    if not a.demo and not a.porta:
        p.error("diz a porta (vê com --listar) ou usa --demo")

    import matplotlib.pyplot as plt
    bd = abrir_bd(a.bd)
    sessao = datetime.now().isoformat(timespec="seconds")
    tempos, distancias = deque(maxlen=200), deque(maxlen=200)

    plt.ion()
    figura, eixo = plt.subplots()
    curva, = eixo.plot([], [])
    eixo.set(title="Distância ao sensor", xlabel="Tempo (s)", ylabel="Distância (cm)",
             ylim=(0, 200))

    fim = time.time() + a.segundos if a.segundos else None
    ultimo_desenho = 0
    n = 0
    try:
        for linha in linhas_demo() if a.demo else linhas_serie(a.porta):
            leitura = interpretar(linha)
            if leitura:
                n += 1
                bd.execute("INSERT INTO leituras VALUES (?,?,?,?)", (sessao, *leitura))
                tempos.append(leitura[0] / 1000)
                distancias.append(math.nan if leitura[1] is None else leitura[1])
            elif linha.strip():
                print("ESP32:", linha.strip())
            if time.time() - ultimo_desenho > 0.2:
                bd.commit()
                curva.set_data(tempos, distancias)
                if tempos:
                    eixo.set_xlim(tempos[0], max(tempos[-1], tempos[0] + 1))
                plt.pause(0.001)
                ultimo_desenho = time.time()
            if (fim and time.time() > fim) or not plt.fignum_exists(figura.number):
                break
    except KeyboardInterrupt:
        pass
    finally:
        bd.commit()
        bd.close()
    if a.guardar:
        figura.savefig(a.guardar, dpi=120)
    print(n, "leituras guardadas em", a.bd)


if __name__ == "__main__":
    main()
