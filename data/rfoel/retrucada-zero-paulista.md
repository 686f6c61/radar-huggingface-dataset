# rfoel/retrucada-zero-paulista

## Resumen

`retrucada-zero-paulista` es una red neuronal de política y valor de pequeno tamano desarrollada por el usuario de Hugging Face rfoel para jugar a truco paulista 1 contra 1, el modo estandar del juego Retrucada. No es un modelo de lenguaje: es una policy network entrenada desde cero mediante self-play con PPO, sin partidas humanas ni destilacion de otros modelos, que aprende las reglas unicamente a traves de las acciones legales que expone el motor del juego.

La arquitectura es un perceptron multicapa (MLP) de 239 entradas, dos capas ocultas de 128 neuronas con activacion ReLU y dos cabezas de salida: una de politica con 10 logits (acciones posibles) y otra de valor con una unica salida acotada por tanh. El modelo completo tiene 48.651 parametros en float32, empaquetados en un unico fichero `model.safetensors` de formato PyTorch.

Su relevancia es acotada pero interesante como referencia: demuestra que un agente competitivo para un juego de cartas con informacion imperfecta puede entrenarse con recursos minimos (una sola CPU, 36 minutos, 96.000 partidas) y publicarse con un encoder de referencia autocontenido en JavaScript. Su utilidad practica queda restringida al ecosistema Retrucada y a la investigacion sobre self-play en juegos de cartas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP: 239 entradas → 128 → 128 (ReLU) → cabeza de politica (10 logits) + cabeza de valor (1, tanh) |
| Parametros totales | 48.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; la entrada es un vector de observacion de 239 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | portugues (pt) e ingles (en); relevante solo para documentacion, no para inferencia |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, layout `nn.Linear` de PyTorch, `weight` en `[out, in]`) |

## Arquitectura y entrenamiento

La red es un MLP completamente conectado con dos capas ocultas de 128 neuronas y activacion ReLU. La capa de politica produce 10 logits correspondientes a las acciones legales del juego (`play0`-`play2`, `hide0`-`hide2`, `raise`, `accept`, `fold`, `playHand`), y la de valor produce un escalar pasado por tanh. La entrada es un vector de 239 dimensiones que codifica exclusivamente lo que un jugador puede ver: sus cartas, la carta volteada, las cartas jugadas boca arriba, la puntuacion y el estado de apuestas. El modelo nunca observa la mano del rival. El layout de caracteristicas esta documentado en `config.json` (campo `feature_blocks`) y el encoder de referencia es `encode.js`, autocontenido y sin dependencias.

El entrenamiento se realizo con PPO en self-play durante 250 iteraciones, totalizando 96.000 partidas. Cada iteracion juega 384 partidas con la siguiente composicion: 40% contra si mismo, 25% contra versiones pasadas y 35% contra los robots del juego (34% easy, 33% medium, 33% hard). La recompensa es binaria: +1 por ganar la partida, -1 por perder. Se aplica una actualizacion PPO por iteracion con 4 epocas, minibatches de 512, optimizador Adam y tasa de aprendizaje 0.001 con decaimiento lineal hasta 0.0001. Una innovacion destacable es el uso de un critico privilegiado: durante el entrenamiento, una segunda red estima el valor viendo tambien la mano del oponente, lo que reduce el ruido de las ventajas; esta red no forma parte del modelo publicado. Toda la implementacion (red, gradientes y PPO) esta escrita en TypeScript sin librerias de machine learning y se entreno en una sola CPU sin GPU en 36 minutos.

## Capacidades

- Juego de truco paulista 1 contra 1: seleccion de accion entre las 10 acciones legales del motor del juego.
- Juego de cartas con informacion imperfecta: decision bajo incertidumbre sobre la mano del rival.
- Apuestas y faroles: el modelo puede subir (`raise`), aceptar (`accept`) o retirarse (`fold`), y jugar cartas boca abajo (`hide`).
- Estimacion de valor de estado: la cabeza de valor devuelve una estimacion acotada entre -1 y 1.
- Enmascaramiento de acciones ilegales: la politica se aplica sobre acciones legales mediante `actionMask`.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni capacidades de agente mas alla del propio juego.

## Casos de uso

- Agente jugador para Retrucada: integrable en el juego mediante el encoder de referencia `encode.js` para generar la observacion, ejecutar la red y seleccionar accion con softmax sobre las acciones legales.
- Baseline de investigacion en self-play: punto de partida reproducible para experimentos con PPO en juegos de cartas de informacion imperfecta, dado su bajo coste de entrenamiento (36 minutos en CPU).
- Evaluacion de robots heuristicos: banco de pruebas para medir el rendimiento de oponentes basados en heuristicas, simulacion o minimax frente a una policy aprendida.
- Estudio de explotabilidad: el propio autor documenta que una red entrenada solo contra este modelo congelado gana el 57,4% de las partidas, lo que lo convierte en un caso de estudio util sobre overfitting en self-play.
- Referencia de implementacion ligera: ejemplo de red de politica y valor en un fichero safetensors de menos de 50.000 parametros, cargable en PyTorch con el codigo incluido en la model card.
- Docencia y divulgacion: ejemplo minimo y completo de un pipeline de RL (entorno, encoder, politica, critico privilegiado y PPO) sin dependencias de frameworks de ML.

## Benchmarks y rendimiento

Resultados publicados por el autor contra los robots del juego y contra la version anterior, 2000 partidas a 12 puntos cada una, alternando asientos, acciones muestreadas de la politica y semillas no usadas en entrenamiento:

| Oponente | Tasa de victoria | Intervalo de confianza al 95% |
|---|---|---|
| easy | 66,6% | 64,5% – 68,6% |
| medium | 64,1% | 62,0% – 66,2% |
| hard | 59,5% | 57,3% – 61,6% |
| version anterior | 56,3% | 54,1% – 58,4% |

Los robots se describen asi: easy juega heuristicas simples y casi nunca farolea; medium estima su probabilidad de ganar la mano por simulacion y sube o acepta por umbrales, faroleando en ocasiones; hard muestrea 200 posibles manos del oponente (ponderando las fuertes si el rival subio) y resuelve cada una por minimax. No se han publicado resultados de benchmarks en la informacion disponible mas alla de esta tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable; 48.651 parametros en float32 ocupan aproximadamente 195 KB, por lo que cabe en cualquier GPU, CPU o incluso en memoria de un navegador.
- GPU recomendadas: no requiere GPU. El propio entrenamiento se realizo en una sola CPU.
- Cabe en consumer GPU: si, en cualquiera, y tambien en CPU sin problema.
- Opciones de despliegue: carga directa en PyTorch con `safetensors` (codigo incluido en la model card); inferencia en JavaScript/TypeScript mediante el encoder de referencia `encode.js`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles de forma numerica; dado el tamano de la red (dos capas de 128 neuronas), la inferencia por accion es del orden de microsegundos en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, el propio autor compara el modelo con la version anterior del mismo proyecto (56,3% de victorias a su favor) y con los robots easy, medium y hard del juego, pero no se aportan datos de otras redes de truco u otros juegos de cartas con los que establecer una comparativa de parametros, contexto o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| retrucada-zero-paulista | 48.651 | no aplica | 59,5% vs hard, 56,3% vs version anterior | MIT | Hugging Face |
| Version anterior (retrucada) | no disponible | no aplica | 43,7% vs version actual | no disponible | no disponible |
| Robots del juego (easy/medium/hard) | no disponible | no aplica | 33,4% / 35,9% / 40,5% vs modelo actual | no disponible | integrados en Retrucada |

## Limitaciones y advertencias

- Solo cubre el juego estandar (paulista): no contempla los oponentes de campana, amuletos ni barajas modificadas.
- Un cambio de reglas del juego (version de reglas) puede hacer que el modelo juegue mal; requiere reentrenamiento. El modelo esta fijado a la version de reglas 8 y version de caracteristicas 1.
- El rendimiento se ha medido unicamente contra los robots del juego, no contra personas.
- Es explotable: una red entrenada exclusivamente contra este modelo congelado gana el 57,4% de las partidas, aunque sea mucho mas debil contra los robots. Un oponente que se adapte a el encontrara debilidades.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no admite prompts; cualquier uso fuera del juego requiere reentrenamiento.
- Los idiomas declarados (pt, en) se refieren a la documentacion, no a capacidades linguisticas del modelo.
- No se documentan sesgos, tasas de alucinacion ni restricciones adicionales de licencia para uso comercial; la licencia MIT permite uso comercial con atribucion, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El repositorio tiene un tamano declarado de 0.0 GB y 41 descargas en el momento de la consulta, lo que sugiere un proyecto de nicho con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rfoel/retrucada-zero-paulista
- Juego Retrucada: https://retrucada.com
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
