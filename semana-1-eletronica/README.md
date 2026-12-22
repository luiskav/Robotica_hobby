# Semana 1: eletrónica básica

**Critério para avançar:** leituras de distância a chegar ao PC, num gráfico

**Missão das crianças:** alarme do quarto, que apita quando alguém se aproxima

O código foi testado sem hardware (`python -m unittest discover -s testes`). Falta experimentá-lo num ESP32 a sério.

## Material

ESP32 com cabo USB, sensor HC-SR04 ou HC-SR04P, servo SG90, buzzer **passivo**, breadboard, fios, 3 resistências de 1 kΩ e 1 de 220 Ω.

## Ligações

Monta sempre com o cabo USB desligado. Confirma os nomes impressos na tua placa: 5V pode aparecer como VIN.

| Peça | Pino da peça | ESP32 |
| --- | --- | --- |
| Sensor | VCC | 5V (HC-SR04) ou 3V3 (HC-SR04P) |
| Sensor | GND | GND |
| Sensor | TRIG | GPIO 5 |
| Sensor | ECHO | GPIO 18, **com divisor de tensão** se usares 5V |
| Servo | Castanho | GND |
| Servo | Vermelho | 5V |
| Servo | Laranja | GPIO 13 |
| Buzzer | Um pino | GPIO 25, através da resistência de 220 Ω |
| Buzzer | Outro pino | GND |

**Divisor de tensão:** o HC-SR04 a 5V devolve 5V no ECHO, e o ESP32 só aguenta 3,3V. Com três resistências de 1 kΩ:

```
ECHO --[1k]--+--[1k]--[1k]-- GND
             |
          GPIO 18
```

Com o HC-SR04P a 3V3 não é preciso: liga o ECHO direto.

## Pôr a funcionar

1. Instala o [Thonny](https://thonny.org).
2. Em *Ferramentas > Opções > Interpretador*, escolhe *MicroPython (ESP32)* e instala o MicroPython na placa a partir daí.
3. Copia para a placa todos os ficheiros da pasta `esp32`, menos o `main.py`.
4. Corre por ordem `teste_1_led.py`, `teste_2_distancia.py` e `teste_3_servo_e_som.py`. Só avanças quando cada um funcionar.
5. Corre `alarme.py`. Se estiver bem, copia também o `main.py`: a partir daí o alarme arranca sozinho.

## Gráfico no PC

Fecha o Thonny primeiro, porque só um programa pode usar a porta USB. Precisa do `main.py` já na placa.

```
cd pc
pip install -r requirements.txt
python registar.py --demo      # experimenta sem ESP32
python registar.py --listar    # mostra as portas
python registar.py COM5        # troca pela tua porta
```

As leituras ficam em `leituras.db` (SQLite), na tabela `leituras`.

## Para as crianças

Mudam só o `config.py`:

- **Mais nova:** `SOM_ALARME`, a lista de notas. Experimentar 262, 330 e 392 (dó, mi, sol).
- **Mais velha:** `DISTANCIA_ALARME_CM`, a distância a que apita. `DISTANCIA_CALMA_CM` tem de ficar sempre maior.

**Desafio:** porque é que há dois limites? Põe os dois iguais, fica parado na fronteira e vê o que acontece.

## Se não funcionar

| Problema | Causa provável |
| --- | --- |
| "sem eco" em todas as leituras | TRIG e ECHO trocados, ou sensor sem alimentação |
| O ESP32 reinicia quando o servo mexe | A porta USB não dá corrente que chegue: usa outra porta ou um carregador |
| Buzzer faz só um clique ou nada | É um buzzer ativo, troca pelo passivo |
| O LED do teste 1 não pisca | Há placas sem LED no GPIO 2: segue para o teste 2 |
| A porta não aparece | Cabo só de carga, ou falta o driver CP2102 ou CH340 |

## Notas
