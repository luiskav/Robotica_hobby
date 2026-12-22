"""Teste 1: o LED da placa pisca 10 vezes."""
from machine import Pin
import time
import config

led = Pin(config.PINO_LED, Pin.OUT)
for _ in range(10):
    led.value(1)
    time.sleep_ms(300)
    led.value(0)
    time.sleep_ms(300)
print("Se piscou, a placa está boa.")
