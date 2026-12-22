"""Alarme do quarto: apita quando alguém se aproxima.

Envia para o PC uma linha por leitura: tempo_ms,distancia_cm,alarme
"""
import time
from machine import Pin
import config
from componentes import Buzzer, SensorDistancia, Servo


def deve_tocar(distancia, a_tocar):
    """Decide se o alarme toca. Sem eco (None) não há ninguém perto.

    Há dois limites para o alarme não ligar e desligar sem parar
    quando alguém fica mesmo na fronteira.
    """
    if distancia is None:
        return False
    if a_tocar:
        return distancia < config.DISTANCIA_CALMA_CM
    return distancia < config.DISTANCIA_ALARME_CM


def correr():
    led = Pin(config.PINO_LED, Pin.OUT)
    sensor = SensorDistancia(config.PINO_TRIGGER, config.PINO_ECHO)
    servo = Servo(config.PINO_SERVO)
    buzzer = Buzzer(config.PINO_BUZZER)
    inicio = time.ticks_ms()
    a_tocar = False
    servo.angulo(config.ANGULO_FECHADO)
    try:
        while True:
            d = sensor.ler_estavel_cm()
            novo = deve_tocar(d, a_tocar)
            if novo != a_tocar:
                servo.angulo(config.ANGULO_ABERTO if novo else config.ANGULO_FECHADO)
            a_tocar = novo
            led.value(a_tocar)
            print("{},{},{}".format(
                time.ticks_diff(time.ticks_ms(), inicio),
                "" if d is None else "{:.1f}".format(d),
                int(a_tocar)))
            if a_tocar:
                buzzer.tocar(config.SOM_ALARME)
            time.sleep_ms(config.PAUSA_ENTRE_LEITURAS_MS)
    finally:
        buzzer.calar()
        led.value(0)


if __name__ == "__main__":
    correr()
