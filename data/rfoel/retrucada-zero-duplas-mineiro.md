# rfoel/retrucada-zero-duplas-mineiro

## Resumen

`retrucada-zero-duplas-mineiro` es una red neuronal de politica y valor muy pequena (70.027 parametros, float32) que juega al truco mineiro en parejas (2×2). La desarrolla el usuario de Hugging Face `rfoel` como parte del proyecto Retrucada, y es la version por parejas de `retrucada-zero-mineiro`, la red 1×1 del mismo proyecto. El modelo se ha entrenado desde cero con PPO en regimen de autoaprendizaje, sin datos de partidas humanas ni destilacion de otros modelos.

La relevancia practica no esta en el tamano ni en un rendimiento de estado del arte, sino en que demuestra que un juego de informacion imperfecta con decisiones cooperativas entre companeros puede resolverse con una MLP de dos capas de 128 neuronas entrenada en 40 minutos sobre 4 hilos de CPU, sin GPU y sin framework de aprendizaje profundo. Es un caso de estudio reproducible de RL self-play aplicado a un dominio con reglas de apuestas.

La entrada es una vista parcial del asiento: cartas propias, historial de jugadas, marcador, estado de apuestas y, cuando corresponde, la peticion de consejo al companero. La salida combina 10 logits de accion enmascarados por las acciones legales y un valor escalar en `[-1, 1]`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP: 406 entradas → 128 → 128 (ReLU) → cabeza de politica (10 logits) y cabeza de valor (1, tanh) |
| Parametros totales | 70.027 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia; la "memoria" es el vector de estado de 406 dimensiones) |
| Tipos de cuantizacion | no disponible; los pesos se publican en float32 |
| Idiomas soportados | pt, en (etiquetas del Hub; el modelo no genera texto, las acciones son identificadores: `joga0`, `cobre0`, `pede`, etc.) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red es un perceptron multicapa de tres capas lineales: 406 entradas, dos capas ocultas de 128 unidades con activacion ReLU y dos cabezas independientes, una de politica con 10 logits y otra de valor con una unica salida pasada por `tanh`. El vector de entrada se construye con `encode.js`, que traduce la vista del asiento a 406 caracteristicas e incluye la mascara de acciones legales; el diseno de ese vector esta documentado en `config.json`. El modelo solo observa lo que ve su asiento: sus cartas, quien jugo que, el marcador, el estado de las apuestas y el consejo del companero cuando la pareja recibe una propuesta de subida. Las cartas del companero son una entrada solo en la mano de diez/once, donde las reglas las muestran.

El entrenamiento consta de 1058 iteraciones de 768 partidas cada una (812.544 partidas en total), con 40 minutos de computo en 4 hilos de CPU, sin GPU y sin libreria de ML. La composicion de asientos fue: 35% la red ocupando los cuatro asientos, 25% una pareja contra una version pasada del modelo, 15% con un bot scriptado de companero contra dos bots, 5% una pareja contra bots y 20% mesas mixtas. La recompensa es +1 por ganar la partida y -1 por perderla, y ambos companeros aprenden con el mismo resultado. Durante el entrenamiento unicamente, un critico adicional observa las otras tres manos; ese critico no juega y no forma parte del modelo publicado. No hay RLHF, DPO ni datos humanos en ninguna fase del proceso.

## Capacidades

- Juego de truco mineiro 2×2 con reglas estandar de 40 cartas y escaleras de subida 1-3-6-9-12 (paulista) o 2-4-8-10-12 (mineiro).
- Seleccion de accion con politica estocastica sobre 10 acciones legales: `joga0`, `joga1`, `joga2`, `cobre0`, `cobre1`, `cobre2`, `pede`, `aceita`, `corre`, `jogaMao`.
- Enmascaramiento de acciones ilegales mediante la mascara que acompaña al vector de entrada.
- Consejo al companero: cuando la pareja es consultada sobre una subida, el modelo emite las acciones aceptar, subir o retirarse como consejo.
- Juego en posicion de pareja cooperativa: la red aprende politicas para los dos puestos de la pareja con la misma senal de recompensa.
- Estimacion de valor de estado en `[-1, 1]` con la cabeza de valor, util como funcion de evaluacion.
- No soporta generacion de texto, razonamiento simbolico general, codigo, matematicas, vision, audio, tool calling ni agentes. Es un modelo de dominio cerrado.

## Casos de uso

- Investigacion en RL self-play sobre juegos de informacion imperfecta: el modelo sirve como punto de partida reproducible para estudiar convergencia de PPO en juegos con mentira y apuestas, porque todo el codigo de codificacion de estado (`encode.js`) y el layout (`config.json`) estan publicados.
- Agente de refuerzo para bots de truco mineiro en aplicaciones de juego: con 70.027 parametros la inferencia es practicamente gratis y cabe en cualquier dispositivo, incluidos moviles y entornos de navegador.
- Generacion de adversarios de entrenamiento: la red puede usarse como oponente en pipelines de investigacion para entrenar y evaluar otros agentes, ya que se ha medido contra bots scriptados y contra la red 1×1.
- Analisis de estrategia de pareja: la cabeza de valor permite puntuar estados y comparar politicas de subida o retirada en partidas generadas, con 26.000 a 38.000 partidas por escenario en las evaluaciones publicadas.
- Docencia en sistemas de aprendizaje reforzado: por su tamano y su coste de entrenamiento (40 minutos en CPU), sirve como ejemplo completo de bucle PPO, autorrecompensa y evaluacion contra yardsticks independientes sin infraestructura de GPU.
- Evaluacion comparativa de bots: la metrica de tasa de victoria contra un oponente fijo (por ejemplo, la red 1×1) se puede reproducir con las configuraciones de semillas descritas, lo que permite auditar el efecto de cambios en la politica.
- Sistema de asesoramiento de jugadas en herramientas de ayuda al jugador, siempre que la licencia MIT y la ausencia de prohibiciones legales del sitio de juego concreto lo permitan.

## Benchmarks y rendimiento

Partidas a 12 puntos, acciones muestreadas de la politica, semillas no vistas en entrenamiento. La red 1×1 nunca se uso en entrenamiento, por lo que actua como vara de medir independiente (juega tratando a cada pareja como un jugador).

| Escenario | Tasa de victoria | Intervalo 95% | Partidas |
|---|---|---|---|
| Pareja contra una pareja de la red 1×1 | 63,4% | ±0,6 | 26.192 |
| Pareja contra una pareja que sube en cada mano a ciegas | 83,1% | ±0,4 | 37.950 |
| Pareja contra dos bots scriptados (reimplementacion) | 79,0% | ±0,5 | 26.704 |
| Con un bot scriptado de companero contra dos bots scriptados (motor original) | 76,8% | ±0,4 | 36.175 |

El autor advierte de que las dos ultimas filas deben leerse con cautela: los bots scriptados (los del modo individual de un sitio de truco en linea) se retiran tan a menudo que una pareja que sube en cada mano sin mirar las cartas ya gana el 79% contra ellos con companero bot, mas que esta red. La fila mas informativa es la comparacion contra la red 1×1. No hay resultados de MMLU, HumanEval, GSM8K ni de ningun benchmark de proposito general, porque no aplican al dominio.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula. Con 70.027 parametros en float32 el peso total es de unos 280 KB, mas las estructuras de codificacion del estado.
- GPU recomendadas: ninguna de forma especifica. No requiere GPU; el propio entrenamiento se ejecuto en 4 hilos de CPU.
- Cabe en GPU de consumo y tambien en Raspberry Pi o en el navegador.
- Opciones de despliegue: cualquier runtime capaz de cargar safetensors y ejecutar tres `nn.Linear` (PyTorch, ONNX Runtime, TorchScript). `vLLM`, `llama.cpp`, `Ollama` y `TGI` no aplican porque no hay tokenizer ni formato de modelo de lenguaje.
- Latencia y throughput: no disponibles como cifra publicada. Por la estructura (dos productos matriciales de 406×128 y 128×128) la latencia por decision esta dominada por el coste del entorno de juego, no por la red.
- Integracion: hace falta el codigo `encode.js` del repositorio para construir los 406 valores de entrada y la mascara de acciones legales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| retrucada-zero-duplas-mineiro | MLP de politica/valor para truco 2×2 | 70.027 | no disponible (estado de 406 dimensiones) | 63,4% contra pareja de la red 1×1 | MIT |
| retrucada-zero-mineiro | Red 1×1 del mismo proyecto Retrucada | no disponible | no disponible (no es secuencia) | actua como yardstick independiente en las pruebas de este modelo | no disponible en la informacion proporcionada |
| Bots scriptados del modo individual de un sitio de truco en linea | Reglas heuristicas | no aplica | no aplica | pierden el 79% incluso contra una pareja que sube a ciegas con companero bot | no disponible |
| Agentes genericos de LLM con tool calling para juegos de cartas | Transformer | miles de millones | decenas de miles de tokens | no disponible en la informacion proporcionada | variable |

No hay otros modelos publicados con 70.000 parametros para truco mineiro 2×2 en la informacion disponible. Las cifras de los bots scriptados provienen del propio autor y corresponden a reimplementaciones con comportamiento de retirada frecuente, no a un baseline estandar de la comunidad.

## Limitaciones y advertencias

- Solo admite reglas estandar de 40 cartas con escaleras 1-3-6-9-12 (paulista) o 2-4-8-10-12 (mineiro). No hay reglas de casa ni senales entre companeros.
- Nunca se ha medido contra personas. El autor lo declara explicitamente y no hay dato de rendimiento humano.
- Nadie ha entrenado un explotador contra la red, por lo que no se conoce su robustez frente a estrategias adversarias optimizadas especificamente contra ella.
- La tasa de victoria contra bots scriptados (76,8% con companero bot contra dos bots, 79,0% contra reimplementacion) es un indicador debil porque esos bots se retiran con frecuencia; usarla como metrica principal sobreestima la calidad estrategica.
- Entrada restringida a la vista del asiento: la red no puede usar informacion de las otras manos salvo en la mano de diez/once, donde las reglas las muestran. Incorporar informacion parcial adicional por fuera del codificador invalida la politica aprendida.
- Dependencia del codificador: cambiar el orden o la semantica de los 406 valores de entrada o de la mascara de acciones exige reentrenar; el layout exacto esta en `config.json`.
- Sin generacion de lenguaje ni explicaciones de la jugada: la salida es un indice de accion y un valor escalar. Cualquier capa de dialogo, aviso o explicacion debe construirse fuera del modelo.
- La utilidad en produccion depende de que el sitio de juego o la aplicacion permitan ayuda automatizada; la licencia MIT no exime de cumplir las condiciones de uso de terceros.
- Modelo de dominio muy estrecho: su arquitectura (406→128→128) esta disenada para las reglas concretas del truco mineiro y no se transfiere sin trabajo adicional a otras variantes de truco u otros juegos.

## Enlaces

- Hugging Face: https://huggingface.co/rfoel/retrucada-zero-duplas-mineiro
- Modelo 1×1 del mismo proyecto: https://huggingface.co/rfoel/retrucada-zero-mineiro
- Sitio del proyecto Retrucada: https://retrucada.com
- Licencia y ficheros del repo: https://huggingface.co/rfoel/retrucada-zero-duplas-mineiro/tree/main (incluye `model.safetensors`, `config.json`, `encode.js` y `LICENSE`)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
