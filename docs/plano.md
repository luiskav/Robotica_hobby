# Plano de robótica em 8 semanas

22 de dezembro de 2026

Em oito semanas, a 6 a 8 horas por semana, constróis um rover com Raspberry Pi que vê, reconhece objetos e decide sozinho para onde ir.

As crianças participam todos os fins de semana, com missões próprias de 1h a 1h30.

## Roadmap

São três POCs, de 4 de janeiro a 28 de fevereiro de 2027. Só se avança quando o critério da semana estiver cumprido.

| Semana | Foco | O que constróis | Critério para avançar |
| --- | --- | --- | --- |
| 1 · 4–10 jan | Eletrónica básica | ESP32 com MicroPython: LED, sensor de distância, servo. Raspberry Pi instalado e acessível por SSH | Leituras de distância a chegar ao PC, num gráfico |
| 2 · 11–17 jan | Montagem | Rover montado, servos calibrados, condução pelo teclado em Python | Anda, vira e pára quando mandas |
| 3 · 18–24 jan | Reagir ao mundo | Desvio de obstáculos e paragem em degraus, com uma máquina de estados | 5 minutos na sala sem bater |
| 4 · 25–31 jan | Controlo | Seguir linha com PID, telemetria em SQLite, afinação em pandas | **POC 1:** 3 voltas seguidas ao circuito |
| 5 · 1–7 fev | Visão clássica | OpenCV: cor, contornos e marcadores ArUco | Segue uma bola colorida |
| 6 · 8–14 fev | Visão com IA | Modelo leve de deteção de objetos a correr no Pi, com medição de imagens por segundo | **POC 2:** reconhece 3 objetos e reage de forma diferente a cada um |
| 7 · 15–21 fev | ROS 2 | Em simulação: nós, tópicos, mapear uma sala e navegar nela | Robô simulado vai do ponto A ao B sozinho |
| 8 · 22–28 fev | Integração | Rover procura um objeto, aproxima-se, regista e avisa | **POC 3:** demo gravada em vídeo e código no GitHub |

A semana 4 é a que mais puxa pelo que já sabes: o PID é matemática aplicada, e afinar com dados registados é análise de dados normal.

## Missões para as crianças

Há uma missão por fim de semana, de 1h a 1h30, pensada para duas crianças. Cada uma acaba com algo a funcionar, e tu avanças a parte técnica nas noites da semana.

| Semana | Missão deles | O que aprendem | O que preparas antes |
| --- | --- | --- | --- |
| 1 | Alarme do quarto: apita quando alguém se aproxima | Sensor, decisão, ação | ESP32 ligado e programa base a correr |
| 2 | Montar o rover, dar-lhe um nome e conduzi-lo | Motores e servos | Servos calibrados e peças separadas por passos |
| 3 | Labirinto de caixas: o rover não pode bater | Regras «se… então…» | Desvio de obstáculos em Python, com a distância e a velocidade fáceis de mudar |
| 4 | Desenhar a pista com fita preta e bater o recorde de voltas | Testar, medir e comparar | Seguir linha a funcionar e tabela de tempos |
| 5 | O rover persegue a bola deles | Como uma câmara vê cores | Deteção de cor afinada para a luz da sala |
| 6 | Escolher 3 objetos e a reação do robô a cada um | A IA acerta e falha | Modelo a correr no Pi |
| 7 | Robô humano: um dá ordens, o outro cumpre de olhos tapados | Instruções precisas e mapas | Percurso sem obstáculos perigosos. O ROS 2 fica só para ti |
| 8 | Caça ao tesouro com o rover e apresentação à família | Juntar tudo e explicar | POC 3 testado de véspera |

**Quem faz o quê**

A missão é a mesma para as duas, com papéis diferentes. Se quiserem, trocam a meio.

| Semana | Criança mais nova | Criança mais velha |
| --- | --- | --- |
| 1 | Liga o sensor e escolhe o som do alarme | Muda no código a distância a que apita |
| 2 | Monta o chassis e as rodas | Monta a direção e a câmara, e testa cada servo |
| 3 | Constrói o labirinto e conduz o primeiro teste | Afina a distância e a velocidade em Python |
| 4 | Desenha a pista e cronometra | Regista os tempos e testa um valor do PID de cada vez |
| 5 | Lança a bola e testa várias cores | Ajusta a gama de cor que a câmara procura |
| 6 | Escolhe os objetos e as reações | Escreve as regras «se vê isto, faz aquilo» |
| 7 | Faz de robô, depois troca | Escreve as ordens numa lista, como um programa |
| 8 | Esconde o tesouro e apresenta o robô | Explica à família como o programa decide |

**Como programam**

- **Blocos:** o kit traz o [EzBlock](https://docs.sunfounder.com/projects/picar-x-v20/en/latest/), programação por blocos que o fabricante recomenda dos 6 aos 12 anos. Precisa de um cartão microSD só para isso, para não apagar o teu.
- **Python:** a criança mais velha começa por mudar 2 ou 3 números no teu programa e, a partir da semana 6, escreve regras simples. A mais nova pode começar pelos blocos.

**Regras de segurança**

- Só os adultos carregam, colocam e tiram as baterias de lítio.
- Ligações elétricas mudam-se sempre com tudo desligado.
- O rover anda no chão, longe de escadas, com peças pequenas fora do alcance de crianças mais novas.

## Custos

Conta com 335 a 430 €, já com o material das crianças. O Raspberry Pi 5 está hoje entre 155 e 180 € e pesa quase metade do total.

| Material | Custo (€) | Base do valor |
| --- | --- | --- |
| Raspberry Pi 5, 4 GB | 155–180 | [Castro Electrónica](https://www.castroelectronica.pt/pt/loja-virtual/raspberry) a 167,09 €; [PCDIGA](https://www.pcdiga.com/loja-raspberry-pi) a 179,90 € |
| Kit rover SunFounder PiCar-X (câmara, sensores e bateria incluídos) | 100–130 | [89,99 USD no fabricante](https://www.sunfounder.com/products/picar-x); IVA e alfândega são estimativa |
| Fonte oficial de 27 W | 13–19 | [Mauser](https://mauser.pt/desenvolvimento-e-maker/raspberry-pi) a 13,30 € |
| Active Cooler | 6–8 | [Mauser](https://mauser.pt/desenvolvimento-e-maker/raspberry-pi) a 5,99 € |
| Cartão microSD de 64 GB | 12–20 | Estimativa |
| ESP32, breadboard, sensores soltos e multímetro | 30–45 | Estimativa |
| Crianças: segundo cartão microSD, fita preta e bola colorida | 17–30 | Estimativa |
| **Total** | **333–432** |  |

O software é todo gratuito: Python, OpenCV, ROS 2 e o simulador.

**Para gastar menos**

- Usar um Raspberry Pi 4 que já tenhas: o kit é compatível e poupas 155 € ou mais.
- Saltar o ESP32 e começar logo no Pi: poupas 30 a 45 €, mas perdes a semana de eletrónica com risco baixo.

## Ritmo semanal

São 6 a 8 horas por semana, 48 a 64 no total.

- **Noite 1 (1h30 a 2h):** aprender o conceito da semana e correr um exemplo.
- **Noite 2 (1h30 a 2h):** adaptar o exemplo ao teu robô.
- **Fim de semana (3h a 4h):** 1h a 1h30 na missão com as crianças; o resto para construir, testar o critério e gravar um vídeo curto.

## Riscos

| Risco | O que fazer |
| --- | --- |
| O kit vem da China e demora [7 a 14 dias úteis](https://www.sunfounder.com/products/picar-x) | Encomendar já. Se atrasar, trocar a semana 2 pela 7, que é só simulação |
| Deteção de objetos lenta no Pi | Modelo mais pequeno e imagem reduzida; em último caso, processar no PC por Wi-Fi |
| ROS 2 rouba tempo ao robô | Fica só em simulação. O kit não traz lidar, por isso mapear a sério fica para depois |
| Uma semana perdida | Cortar os marcadores ArUco da semana 5, nunca o POC 3 |
| O EzBlock não funcionar no Raspberry Pi 5 | Confirmar com o fabricante antes de comprar o segundo cartão. Alternativa: eles mudam valores no teu programa em Python |
| As crianças perderem o interesse | Parar ao fim de 1h, deixá-las escolher a missão e nunca depurar código com elas à espera |

As baterias do rover são de lítio: carregar sempre à vista e nunca usar uma que esteja danificada ou inchada.

## Próximas etapas

- [ ] Ver se já tens em casa um Raspberry Pi 4 ou 5, cartão microSD ou ESP32
- [ ] Até 24 de dezembro: encomendar o kit PiCar-X, que é o que demora mais
- [ ] Até 29 de dezembro: comprar em Portugal o Pi, a fonte, o cooler, o cartão e o ESP32
- [ ] Até 3 de janeiro: mostrar as missões às crianças e combinar quem começa em cada papel
- [x] Criar o repositório no GitHub
- [ ] Até 3 de janeiro: bloquear na agenda as duas noites e o fim de semana
- [ ] Até 3 de janeiro: confirmar que o teu PC corre [ROS 2 Jazzy](https://docs.ros.org/en/jazzy/Installation.html), em Ubuntu 24.04 ou em Docker
- [ ] 4 de janeiro: arrancar a semana 1
- [ ] 9 ou 10 de janeiro: primeira missão com as crianças, o alarme do quarto
- [ ] 28 de fevereiro: decidir o passo seguinte, com base no que mais gostaste: visão, controlo ou ROS 2 com lidar

## Fontes

Preços consultados a 22 de dezembro de 2026; confirma stock e valor antes de comprar.

- [SunFounder PiCar-X: preço, conteúdo e envio](https://www.sunfounder.com/products/picar-x)
- [Tutoriais do PiCar-X em Python](https://docs.sunfounder.com/projects/picar-x-v20/en/latest/)
- [Castro Electrónica: Raspberry Pi](https://www.castroelectronica.pt/pt/loja-virtual/raspberry)
- [PCDIGA: Raspberry Pi](https://www.pcdiga.com/loja-raspberry-pi)
- [Mauser: fonte e cooler](https://mauser.pt/desenvolvimento-e-maker/raspberry-pi)
- [ROS 2 no Raspberry Pi](https://docs.ros.org/en/jazzy/How-To-Guides/Installing-on-Raspberry-Pi.html)
