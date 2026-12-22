# Números que podes mudar. Grava este ficheiro no ESP32 e volta a correr o programa.

DISTANCIA_ALARME_CM = 50    # apita quando algo está mais perto do que isto
DISTANCIA_CALMA_CM = 60     # só se cala quando se afasta mais do que isto
PAUSA_ENTRE_LEITURAS_MS = 100

ANGULO_FECHADO = 0          # posição do servo em descanso
ANGULO_ABERTO = 90          # posição do servo quando o alarme toca

# Som do alarme: lista de (nota em Hz, duração em ms). Nota 0 = silêncio.
SOM_ALARME = [(880, 80), (0, 40), (1320, 80)]

# Pinos do ESP32. Só mudas isto se mudares os fios.
PINO_LED = 2
PINO_TRIGGER = 5
PINO_ECHO = 18
PINO_SERVO = 13
PINO_BUZZER = 25
