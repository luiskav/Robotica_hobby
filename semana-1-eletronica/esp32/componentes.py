"""Peças do alarme: sensor de distância, servo e buzzer passivo."""
from machine import Pin, PWM, time_pulse_us
import time


class SensorDistancia:
    """HC-SR04 ou HC-SR04P. Mede o tempo que o som demora a ir e voltar."""

    TEMPO_MAXIMO_US = 25000     # cerca de 4 metros

    def __init__(self, pino_trigger, pino_echo):
        self.trigger = Pin(pino_trigger, Pin.OUT, value=0)
        self.echo = Pin(pino_echo, Pin.IN)

    def ler_cm(self):
        """Distância em cm, ou None se não houver eco."""
        self.trigger.value(0)
        time.sleep_us(5)
        self.trigger.value(1)
        time.sleep_us(10)
        self.trigger.value(0)
        duracao = time_pulse_us(self.echo, 1, self.TEMPO_MAXIMO_US)
        if duracao < 0:
            return None
        # O som anda 0,0343 cm por microssegundo; a dividir por 2 (ida e volta).
        return duracao * 0.0343 / 2

    def ler_estavel_cm(self, n=3):
        """Mediana de n leituras: ignora um valor disparatado."""
        leituras = []
        for _ in range(n):
            d = self.ler_cm()
            if d is not None:
                leituras.append(d)
            time.sleep_ms(30)   # deixa o eco anterior desaparecer
        if not leituras:
            return None
        leituras.sort()
        return leituras[len(leituras) // 2]


class Servo:
    """Servo SG90: 0 a 180 graus = impulsos de 0,5 a 2,4 ms, 50 por segundo."""

    def __init__(self, pino):
        self.pwm = PWM(Pin(pino), freq=50, duty_ns=0)

    def angulo(self, graus):
        graus = max(0, min(180, graus))
        self.pwm.duty_ns(int(500000 + graus * 1900000 / 180))


class Buzzer:
    """Buzzer passivo: toca a nota que lhe dermos."""

    def __init__(self, pino):
        self.pwm = PWM(Pin(pino), freq=1000, duty_u16=0)

    def tocar(self, som):
        for nota, duracao_ms in som:
            if nota:
                self.pwm.freq(nota)
                self.pwm.duty_u16(32768)
            else:
                self.pwm.duty_u16(0)
            time.sleep_ms(duracao_ms)
        self.calar()

    def calar(self):
        self.pwm.duty_u16(0)
