# wwqcleverghost/balatro-ppo

## Resumen

Balatro PPO es un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) para jugar a Balatro, el roguelike de cartas basado en poker. Lo desarrolla el usuario wwqcleverghost y se publica en Hugging Face como un repositorio de 1,0 GB con checkpoints de tres fases de entrenamiento. El agente interactua con el juego a traves de un mod (Lovely) que expone la partida mediante un puente local TCP/JSON, y una unica red neuronal toma todas las decisiones de la run: jugar y descartar cartas, elegir ciegas, comprar en la tienda, abrir sobres, seleccionar objetivos de tarots y espectrales y ordenar los jokers.

El modelo resuelve un problema de control secuencial de horizonte largo con un espacio de acciones heterogeneo: la red debe operar tanto en la fase de mano como en la tienda y en la gestion de objetos. La relevancia practica es doble: por un lado, demuestra que un agente PPO entrenado desde cero puede completar la run completa de un roguelike complejo; por otro, sirve como referencia reproducible de entrenamiento de RL en juegos con estado parcialmente observable y acciones de distinto tipo.

Los resultados publicados son modestos pero medibles: el checkpoint final gana el 2,0 % de las runs (intervalo de confianza del 95 %: 0,9-4,3 %) sobre 300 semillas fijas, con una media de 13,7 ciegas superadas por run y un 68,7 % de runs que alcanzan el ante 5. El repositorio incluye videos de evaluacion, curvas de entrenamiento y una tabla comparativa de checkpoints por fase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para RL (PPO); arquitectura concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente de RL sobre estado del juego, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`) |
| Tamano del repositorio | 1,0 GB |
| Algoritmo de entrenamiento | PPO (Proximal Policy Optimization) |
| Entorno | Balatro via mod Lovely, puente local TCP/JSON |
| Checkpoint final | `final/stage3_final_4921k.pt` (4,92 M pasos) |

## Arquitectura y entrenamiento

El modelo es un agente de aprendizaje por refuerzo entrenado con PPO desde cero. No es un transformer ni un modelo de lenguaje: es una politica neuronal que recibe el estado del juego a traves de un puente TCP/JSON expuesto por un mod de Balatro (Lovely) y emite acciones discretas sobre el espacio de decisiones del juego. La arquitectura exacta de la red (capas, dimensiones, tipo de codificador de estado) no se detalla en la informacion disponible.

El entrenamiento se divide en tres fases incrementales. La fase 1 cubre solo la gestion de manos y descartes; la fase 2 anade la tienda, los sobres Buffoon y Celestial y la eleccion de ciegas; la fase 3 incorpora tarots, espectrales, todos los sobres y el orden de los jokers. El checkpoint final corresponde a 4,92 millones de pasos de la fase 3. La evaluacion se realiza sobre una lista fija de semillas (`20261220`) para garantizar comparabilidad entre checkpoints, y el juego es determinista al reproducir semilla y acciones. No se mencionan datos sobre composicion del dataset, recompensas, hiperparametros de PPO ni tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Juego completo de Balatro en una unica politica: seleccion de cartas para jugar y descartar, eleccion de ciega, compra y venta en tienda, reroll, apertura y seleccion de sobres, uso de tarots y espectrales, seleccion de objetivos y reordenacion de jokers.
- Toma de decisiones multi-paso a lo largo de una run completa (hasta 24 ciegas o mas si un vale reduce el ante).
- Gestion de recursos economicos en la tienda (comprar, vender, reroll, terminar tienda).
- Aprendizaje de politica estocastica: las acciones se muestrean de la politica durante la evaluacion.
- No dispone de capacidades de lenguaje natural, vision, tool calling ni razonamiento simbolico; su dominio esta limitado al entorno de Balatro.
- Soporte multilingue: no aplica.

## Casos de uso

- Evaluacion de algoritmos de RL en juegos de cartas con horizonte largo: el repositorio ofrece checkpoints por fase y una lista de semillas fija, lo que permite reproducir curvas de aprendizaje y comparar variantes de PPO en un entorno determinista.
- Investigacion sobre espacios de acciones heterogeneos: el agente combina acciones de mano, tienda, sobres y gestion de objetos en una sola politica, lo que lo convierte en un banco de pruebas para tecnicas de enmascarado de acciones y normalizacion de recompensas.
- Desarrollo de agentes para roguelikes con estado parcialmente observable: el puente TCP/JSON y el mod Lovely sirven como infraestructura reutilizable para conectar otros agentes al juego.
- Generacion de datos de demostracion y videos: los videos incluidos (runs ganadas y perdidas en distintas fases) permiten analizar cualitativamente el comportamiento de la politica en situaciones concretas como el jefe del ante 8.
- Comparacion de estrategias de curriculum: las tres fases documentadas (manos, tienda, objetos) ofrecen un ejemplo practico de entrenamiento incremental con evaluacion intermedia.
- Benchmark de robustez entre semillas: la evaluacion sobre 300 semillas con intervalos de confianza sirve como plantilla metodologica para medir varianza en agentes de RL.
- Analisis de distribucion de acciones: la tabla de frecuencias por fase (por ejemplo, 25,0 % de jugadas y 19,3 % de descartes en la fase 3) permite estudiar como cambia la politica al ampliar el espacio de acciones.

## Benchmarks y rendimiento

Evaluacion del checkpoint final (`final/stage3_final_4921k.pt`), Red Deck, White Stake, 300 semillas fijas, acciones muestreadas de la politica:

| Metrica | Valor |
|---|---|
| Runs ganadas | 2,0 % (IC 95 %: 0,9-4,3 %) |
| Ciegas superadas por run (media / mediana) | 13,7 / 14 |
| Runs que alcanzan ante 5 | 68,7 % |
| Runs que alcanzan ante 8 | 3,7 % |
| Jokers al final de la run | 3,8 |

Comparativa de checkpoints sobre la misma lista de semillas:

| Checkpoint | Fase | Runs | Ganadas (IC 95 %) | Ciegas (media / mediana / max) | Ante 3 / 5 / 8 |
|---|---|---|---|---|---|
| `s1_000020k` (0,02 M pasos) | 1 | 100 | 0,0 % (0,0-3,7 %) | 0,16 / 0 / 1 | 0,0 % / 0,0 % / 0,0 % |
| `s1_final` (0,09 M pasos) | 1 | 300 | 0,0 % (0,0-1,3 %) | 2,36 / 2 / 5 | 0,0 % / 0,0 % / 0,0 % |
| `s2_0410k` (0,41 M pasos) | 2 | 100 | 0,0 % (0,0-3,7 %) | 9,46 / 11 / 19 | 69,0 % / 36,0 % / 0,0 % |
| `s2_1352k` (1,35 M pasos) | 2 | 100 | 0,0 % (0,0-3,7 %) | 11,23 / 12 / 23 | 80,0 % / 49,0 % / 1,0 % |
| `s2_2621k` (2,62 M pasos) | 2 | 100 | 0,0 % (0,0-3,7 %) | 12,89 / 14 / 29 | 86,0 % / 61,0 % / 4,0 % |
| `s2_final` (3,95 M pasos) | 2 | 300 | 1,3 % (0,5-3,4 %) | 12,31 / 13 / 30 | 84,0 % / 51,3 % / 3,0 % |
| `s3_1229k` (1,23 M pasos) | 3 | 100 | 2,0 % (0,6-7,0 %) | 13,74 / 14 / 24 | 87,0 % / 62,0 % / 8,0 % |
| `s3_2458k` (2,46 M pasos) | 3 | 100 | 6,0 % (2,8-12,5 %) | 13,42 / 14 / 26 | 80,0 % / 65,0 % / 11,0 % |
| `s3_3686k` (3,69 M pasos) | 3 | 100 | 2,0 % (0,6-7,0 %) | 12,92 / 14 / 26 | 83,0 % / 62,0 % / 2,0 % |
| `s3_final` (4,92 M pasos) | 3 | 300 | 2,0 % (0,9-4,3 %) | 13,65 / 14 / 26 | 85,3 % / 68,7 % / 3,7 % |

Distribucion de acciones del modelo final (porcentaje sobre todas las decisiones en evaluacion):

| Accion | Fase 1 | Fase 2 | Fase 3 |
|---|---|---|---|
| play | 55,8 % | 24,9 % | 25,0 % |
| discard | 44,2 % | 23,0 % | 19,3 % |
| select_blind | 0,0 % | 12,1 % | 12,2 % |
| buy | 0,0 % | 15,1 % | 16,7 % |
| sell | 0,0 % | 4,6 % | 3,9 % |
| reroll | 0,0 % | 3,3 % | 2,1 % |
| end_shop | 0,0 % | 11,2 % | 11,3 % |
| pack_pick | 0,0 % | 5,1 % | 7,0 % |
| pack_skip | 0,0 % | 0,8 % | 1,4 % |
| use | 0,0 % | 0,0 % | 0,1 % |
| target | 0,0 % | 0,0 % | 0,5 % |
| move | 0,0 % | 0,0 % | 0,4 % |

No se han publicado resultados de benchmarks frente a otros agentes de Balatro en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint final es un archivo PyTorch dentro de un repositorio de 1,0 GB; el tamano exacto del modelo cargado en memoria no se detalla.
- GPU recomendadas: no disponible. Al tratarse de una politica de RL de dominio especifico, es probable que la inferencia sea ligera, pero no hay datos publicados sobre requisitos.
- Cabe en GPU de consumo: no confirmado; no se especifica el tamano de la red.
- Opciones de despliegue: inferencia mediante PyTorch cargando los checkpoints `.pt`; el agente requiere el juego Balatro, el mod Lovely y el puente TCP/JSON local para interactuar con el entorno. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre agentes de RL comparables para Balatro en la documentacion proporcionada. La tabla siguiente recoge unicamente los datos disponibles del propio modelo y de sus checkpoints internos:

| Modelo / checkpoint | Pasos | Runs ganadas | Ciegas medias | Licencia |
|---|---|---|---|---|
| `s3_final` (Balatro PPO) | 4,92 M | 2,0 % | 13,65 | no disponible |
| `s2_final` (Balatro PPO) | 3,95 M | 1,3 % | 12,31 | no disponible |
| `s1_final` (Balatro PPO) | 0,09 M | 0,0 % | 2,36 | no disponible |

Comparativa con alternativas externas: no disponible.

## Limitaciones y advertencias

- Tasa de victoria baja: 2,0 % de runs ganadas sobre 300 semillas, con un intervalo de confianza amplio (0,9-4,3 %). Las cifras deben leerse junto a los intervalos, no como valores puntuales.
- Varianza alta entre checkpoints de la misma fase: en la fase 3, `s3_2458k` obtiene un 6,0 % de victorias con 100 runs, frente al 2,0 % de `s3_final` con 300 runs; las muestras pequenas limitan la precision.
- Evaluacion restringida a una configuracion concreta: Red Deck y White Stake. No hay datos sobre otros mazos, stakes o modificadores.
- El agente depende de un mod externo (Lovely) y de un puente TCP/JSON local; no es un modelo autonomo ni portable fuera de ese entorno.
- Uso de acciones avanzadas muy bajo en la fase 3: `use` (0,1 %), `target` (0,5 %) y `move` (0,4 %), lo que sugiere que la politica apenas explota tarots, espectrales y reordenacion de jokers.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque el modelo no es de lenguaje natural; esas categorias no aplican.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.
- La model card incluye texto en chino ademas del ingles; no se indica si el autor mantiene documentacion en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/wwqcleverghost/balatro-ppo
- Checkpoint final: https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/final/stage3_final_4921k.pt
- Video de run ganada en fase 3 (ante 8, jefe Crimson Heart): https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage3_ante8_boss_win.mp4
- Video de run tipica en fase 3 (derrota en ante 5, jefe The Water): https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage3_typical_ante5_boss_gameover.mp4
- Video de run ganada en fase 2 (ante 8): https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage2_ante8_boss_win.mp4
- Video de run en fase 1 (derrota en ante 2): https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage1_ante2_boss_gameover.mp4
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
