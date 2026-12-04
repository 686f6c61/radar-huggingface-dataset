# rfoel/retrucada-zero-mineiro

## Resumen

retrucada-zero-mineiro es una red neuronal de política y valor desarrollada por el usuario rfoel para jugar a truco mineiro 1×1, el modo estándar del juego Retrucada. Se trata de un modelo de aprendizaje por refuerzo entrenado desde cero mediante self-play con PPO, sin datos de partidas humanas ni destilación de otro modelo: la red solo conoce las reglas a través de las acciones legales que expone el motor del juego. Es, por tanto, un ejemplo de agente especializado en un dominio muy concreto, no un modelo de lenguaje.

La arquitectura es un perceptrón multicapa (MLP) de 239 entradas, dos capas ocultas de 128 neuronas con activación ReLU, y dos cabezas de salida: una política de 10 logits sobre las acciones legales y una cabeza de valor escalar con activación tanh. Con 48.651 parámetros en float32, el modelo ocupa apenas unos kilobytes y se distribuye en un único archivo `model.safetensors`.

Su relevancia es la de un caso de estudio de entrenamiento por refuerzo eficiente: el autor implementó red, gradientes y PPO íntegramente en TypeScript sin librerías de machine learning, y entrenó el modelo en una sola CPU en 20 minutos. Sirve como referencia para quienes quieran construir agentes de juego ligeros y reproducibles, aunque su utilidad práctica queda acotada al ecosistema de Retrucada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa): 239 → 128 → 128 (ReLU) → cabeza de política (10 logits) y cabeza de valor (1, tanh) |
| Parametros totales | 48.651 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; la observación es un vector de 239 características) |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | Portugués (pt) e inglés (en), según los tags de la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, disposición PyTorch `nn.Linear`, `weight` con forma `[out, in]`) |

## Arquitectura y entrenamiento

La red recibe un vector de 239 características que codifica únicamente lo que un jugador puede ver: sus propias cartas, la carta girada, las cartas jugadas boca arriba, la puntuación y el estado de apuestas. Nunca ve la mano del oponente. El encoder de referencia es `encode.js`, autocontenido y sin dependencias, y el desglose de bloques de características está documentado en `config.json` mediante el campo `feature_blocks` y sus descripciones en el campo `doc`. La política produce 10 acciones posibles (`play0`, `play1`, `play2`, `hide0`, `hide1`, `hide2`, `raise`, `accept`, `fold`, `playHand`), y las acciones ilegales deben enmascararse antes del softmax mediante `actionMask`.

El entrenamiento se realizó con self-play y PPO durante 250 iteraciones, 96.000 partidas en total. Cada iteración juega 384 partidas: un 40 % contra sí mismo, un 25 % contra versiones pasadas y un 35 % contra los robots del juego (34 % easy, 33 % medium, 33 % hard). Después se aplica una actualización PPO con 4 épocas, minibatches de 512, optimizador Adam y tasa de aprendizaje 0,001 con decaimiento lineal hasta 0,0001. La recompensa es +1 por ganar la partida y -1 por perder, sin señal intermedia. Como innovación destacable, se usó un crítico privilegiado durante el entrenamiento: una segunda red que estima el valor viendo también la mano del oponente, lo que reduce el ruido de las ventajas; ese crítico no forma parte del modelo publicado. Todo el sistema (red, gradientes y PPO) está escrito en TypeScript sin librerías de ML y se entrenó en una sola CPU en 20 minutos.

## Capacidades

- Juego de truco mineiro 1×1: selección de acción entre 10 posibles (jugar carta por posición, jugar boca abajo, subir la apuesta, aceptar, retirarse y jugar la mano).
- Estimación de valor de estado: la cabeza de valor devuelve un escalar en [-1, 1] que aproxima la probabilidad de ganar la partida desde la perspectiva del jugador.
- Política con enmascaramiento de acciones ilegales: solo considera movimientos legales según el motor del juego.
- Juego sin información perfecta: opera únicamente con la observación parcial disponible para un jugador.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni generación de texto; no es un modelo de lenguaje.

## Casos de uso

- Agente de referencia para Retrucada: integrar la red como oponente o compañero controlado por ordenador en el juego, cargando `model.safetensors` en PyTorch y usando `encode.js` para construir la observación en cada turno.
- Investigación en aprendizaje por refuerzo: servir de ejemplo reproducible de un pipeline PPO completo con self-play, crítico privilegiado y entrenamiento en CPU, útil para docencia o para comparar variantes de PPO en dominios de información imperfecta.
- Evaluación de robots heurísticos: usar el modelo como baremo para medir la calidad de los robots easy, medium y hard del juego, replicando el protocolo de 2000 partidas a 12 puntos con semillas no vistas en entrenamiento.
- Desarrollo de agentes ligeros en el navegador: al ser una MLP de 48.651 parámetros y disponer de un encoder en JavaScript sin dependencias, puede ejecutarse en un cliente web o en Node.js sin infraestructura de GPU.
- Pruebas de regresión de reglas: emplear el agente para detectar cambios de comportamiento tras modificaciones del motor del juego, teniendo en cuenta que un cambio de versión de reglas exige reentrenar el modelo.
- Base para experimentos de self-play: partir de esta red y de su esquema de entrenamiento para explorar variantes (otras recompensas, otros currículos de oponentes, distintas arquitecturas) en juegos de cartas con información oculta.

## Benchmarks y rendimiento

Resultados publicados en la model card contra los robots del juego, con 2000 partidas a 12 puntos por oponente, alternando asientos, acciones muestreadas de la política y semillas no usadas en entrenamiento:

| Oponente | Tasa de victoria | Intervalo de confianza al 95 % |
|---|---|---|
| easy | 59,1 % | 56,9 % – 61,2 % |
| medium | 59,0 % | 56,8 % – 61,1 % |
| hard | 54,8 % | 52,6 % – 57,0 % |

El autor señala que las partidas de mineiro son cortas (unas 6 manos frente a 10 en paulista), por lo que los resultados se acercan al 50 %; los propios robots están más igualados entre sí en este modo (hard gana a medium alrededor del 58 % de las veces, frente al 66 % en paulista).

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; el modelo en float32 ocupa aproximadamente 195 KB (48.651 parámetros × 4 bytes), más el overhead del runtime.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU consumer e incluso en dispositivos de bajas prestaciones; también en el navegador mediante una implementación en JavaScript.
- Opciones de despliegue: PyTorch con `safetensors.torch.load_file`, o cualquier runtime que cargue safetensors; el encoder de referencia es `encode.js` en JavaScript.
- Latencia y throughput: no publicados; por el tamaño de la red, la inferencia por turno es del orden de microsegundos a milisegundos en CPU.
- Entrenamiento: el autor lo realizó en una sola CPU en 20 minutos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un agente especializado en un juego concreto, sin equivalentes públicos identificados en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| retrucada-zero-mineiro | 48.651 | No aplica | 54,8 % – 59,1 % de victorias frente a los robots del juego | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo cubre el juego estándar (mineiro): no contempla las particularidades de los oponentes de campaña, los amuletos ni las barajas modificadas.
- Un cambio en la versión de reglas del juego puede hacer que el modelo juegue mal; en ese caso debe reentrenarse.
- La calidad de juego se ha medido únicamente contra los robots del juego, no contra personas.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no admite prompts.
- Riesgo de alucinación no aplicable en el sentido habitual; el riesgo equivalente es una política que elige acciones legales pero subóptimas en estados poco representados en entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; conviene revisar el archivo `LICENSE` del repositorio para los términos exactos.
- Para producción, es imprescindible enmascarar las acciones ilegales antes del softmax; omitir este paso produce acciones inválidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rfoel/retrucada-zero-mineiro
- Juego Retrucada: https://retrucada.com
- Repositorio y paper: no disponibles en la información proporcionada
- Demos y blogs: no disponibles en la información proporcionada
