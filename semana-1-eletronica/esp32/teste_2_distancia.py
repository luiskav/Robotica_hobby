"""Teste 2: 30 leituras de distância. Mexe a mão à frente do sensor."""
import time
import config
from componentes import SensorDistancia

sensor = SensorDistancia(config.PINO_TRIGGER, config.PINO_ECHO)
for _ in range(30):
    d = sensor.ler_cm()
    print("sem eco" if d is None else "{:.1f} cm".format(d))
    time.sleep_ms(300)
