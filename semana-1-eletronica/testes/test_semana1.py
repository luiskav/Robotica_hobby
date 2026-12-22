"""Testes sem ESP32: python -m unittest discover -s testes"""
import pathlib
import sys
import types
import unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path[:0] = [str(RAIZ / "esp32"), str(RAIZ / "pc")]

ecos = []


class Pin:
    OUT, IN = 1, 0

    def __init__(self, n, modo=None, value=0):
        self.v = value

    def value(self, v=None):
        if v is None:
            return self.v
        self.v = v


class PWM:
    def __init__(self, pino, freq=0, duty_ns=0, duty_u16=0):
        self.ns, self.u16, self.f = duty_ns, duty_u16, freq

    def duty_ns(self, v):
        self.ns = v

    def duty_u16(self, v):
        self.u16 = v

    def freq(self, v):
        self.f = v


sys.modules["machine"] = types.SimpleNamespace(
    Pin=Pin, PWM=PWM, time_pulse_us=lambda *_: ecos.pop(0))

import time  # noqa: E402
time.sleep_us = time.sleep_ms = lambda _: None

import alarme  # noqa: E402
import componentes  # noqa: E402
import config  # noqa: E402
import registar  # noqa: E402


class Testes(unittest.TestCase):
    def test_distancia(self):
        ecos[:] = [2915, -1]
        s = componentes.SensorDistancia(1, 2)
        self.assertAlmostEqual(s.ler_cm(), 50, places=0)
        self.assertIsNone(s.ler_cm())

    def test_mediana_ignora_disparate(self):
        ecos[:] = [2915, 200, 2930]
        s = componentes.SensorDistancia(1, 2)
        self.assertAlmostEqual(s.ler_estavel_cm(), 50, places=0)

    def test_servo_limites(self):
        s = componentes.Servo(1)
        for graus, ns in ((0, 500000), (90, 1450000), (180, 2400000), (999, 2400000)):
            s.angulo(graus)
            self.assertEqual(s.pwm.ns, ns)

    def test_buzzer_acaba_calado(self):
        b = componentes.Buzzer(1)
        b.tocar(config.SOM_ALARME)
        self.assertEqual(b.pwm.u16, 0)

    def test_decisao(self):
        self.assertTrue(alarme.deve_tocar(40, False))
        self.assertFalse(alarme.deve_tocar(55, False))
        self.assertTrue(alarme.deve_tocar(55, True))
        self.assertFalse(alarme.deve_tocar(70, True))
        self.assertFalse(alarme.deve_tocar(None, True))

    def test_interpretar(self):
        self.assertEqual(registar.interpretar("1234,56.7,1\r\n"), (1234, 56.7, 1))
        self.assertEqual(registar.interpretar("10,,0"), (10, None, 0))
        self.assertIsNone(registar.interpretar("Traceback, x, y"))


if __name__ == "__main__":
    unittest.main()
