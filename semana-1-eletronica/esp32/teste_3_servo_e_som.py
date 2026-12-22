"""Teste 3: o servo vai a 0, 90 e 180 graus e o buzzer toca o alarme."""
import time
import config
from componentes import Buzzer, Servo

servo = Servo(config.PINO_SERVO)
buzzer = Buzzer(config.PINO_BUZZER)
for graus in (0, 90, 180, 90, 0):
    print("Servo a", graus, "graus")
    servo.angulo(graus)
    time.sleep_ms(700)
buzzer.tocar(config.SOM_ALARME)
