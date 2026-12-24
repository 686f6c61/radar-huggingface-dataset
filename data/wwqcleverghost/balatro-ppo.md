# wwqcleverghost/balatro-ppo

## Resumen
`wwqcleverghost/balatro-ppo` es un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) para jugar a Balatro, el roguelike de cartas basado en poker. Lo desarrolla el usuario wwqcleverghost y se publica en Hugging Face bajo licencia MIT. El problema que resuelve es el control integral de una partida completa mediante una unica red neuronal: seleccion de manos y descartes, eleccion de ciegas, gestion de la tienda, compra de sobres, objetivos de tarots y cartas espectrales, y orden de los comodines (jokers).

El entorno de juego se expone a traves de un mod de Lovely que abre un puente local TCP/JSON, de modo que el entrenamiento se realiza desde cero contra el juego real y de forma determinista por semilla. El repositorio incluye checkpoints de tres fases de entrenamiento (hasta 4,92 millones de pasos) y evaluaciones sobre 300 semillas fijas. Es relevante ahora como ejemplo reproducible de RL aplicado a un juego comercial de reglas complejas, con metricas de exito publicadas (2,0 % de partidas ganadas en la evaluacion final, 13,7 ciegas superadas de media) y videos de partidas completas.

El tamano del repositorio es de 2,4 GB. Los detalles de arquitectura de la red, numero de parametros, cuantizaciones e idiomas no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica entrenada con PPO (RL); detalles de la red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente por decisiones, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoints de PyTorch (`.pt`) |

## Arquitectura y entrenamiento
El modelo es un agente de politica unica entrenado con PPO desde cero. Una sola red toma todas las decisiones de una partida: jugar o descartar cartas, seleccionar ciegas, comprar, vender y rerolear en la tienda, elegir o saltar sobres, aplicar tarots y cartas espectrales con sus objetivos, y reordenar comodines. La interaccion con el juego se realiza mediante un mod de Lovely que expone el estado y las acciones por un puente TCP/JSON local; el juego es determinista por semilla, lo que permite reproducir exactamente las evaluaciones.

El entrenamiento se estructuro en tres fases incrementales: la fase 1 (hasta 0,09 millones de pasos) solo cubre manos y descartes; la fase 2 (hasta 3,95 millones de pasos) anade tienda, sobres Buffoon/Celestial y eleccion de ciegas; la fase 3 (hasta 4,92 millones de pasos) incorpora tarots, espectrales, todos los sobres y el orden de comodines. El checkpoint final es `final/stage3_final_4921k.pt`, evaluado en mazo Rojo y apuesta Blanca sobre 300 semillas fijas (lista `20261220`). No se indican en la informacion disponible el numero de tokens de entrenamiento ni detalles de la funcion de recompensa, arquitectura de la red o hiperparametros de PPO.

## Capacidades
- Control completo de una partida de Balatro con una unica politica: jugar, descartar, elegir ciego, gestionar tienda, abrir sobres, aplicar tarots y espectrales y reordenar comodines.
- Seleccion de objetivos para cartas que lo requieren (tarots y espectrales) y orden de activacion de comodines en la fase 3.
- Decisiones multi-paso dentro de una misma partida, con horizonte que llega hasta la ciega de jefe del ante 8 en las partidas ganadas.
- Aprendizaje por refuerzo reproducible: entorno deterministico por semilla y evaluacion con acciones muestreadas de la politica.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision ni tool calling: no es un modelo de lenguaje.

## Casos de uso
- Investigacion en RL aplicado a juegos con reglas complejas: el repositorio sirve como referencia reproducible (entorno TCP/JSON, semillas fijas y curvas de entrenamiento) para estudiar PPO en un dominio con acciones de tipo mixto y horizonte largo.
- Agente de referencia para benchmarks de Balatro: evaluar politicas propias contra el checkpoint `stage3_final_4921k.pt` usando la misma lista de semillas (`20261220`) y las mismas metricas (porcentaje de victorias, ciegas superadas y ante alcanzado).
- Aprendizaje curricular incremental: la serie de checkpoints de las fases 1, 2 y 3 permite analizar como crece la cobertura de acciones (de 55,8 %/44,2 % de jugar/descartar en la fase 1 a incluir tienda, sobres y objetivos en la fase 3).
- Analisis de comportamiento de politica: el reparto de decisiones por accion publicado por el autor (por ejemplo, 25,0 % jugar, 19,3 % descartar y 16,7 % comprar en la fase 3) permite comprobar sesgos y modos degenerados de una politica entrenada.
- Generacion de datos y demostraciones: reproducir partidas concretas por semilla y grabar videos o trazas para documentar casos de exito y de fallo (por ejemplo, derrotas tipicas en el ante 5).
- Docencia y divulgacion sobre RL: los videos incluidos (partidas completas a 6x de velocidad y ciegas individuales a 1,5x) se pueden usar para ilustrar como una politica aprende a gestionar economia y construccion de mazo en un roguelike.
- Base para experimentos de extension: al exponerse el juego por TCP/JSON, el agente se puede conectar a variantes del entorno o a nuevos mazos y apuestas para comparar transferencia.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre 300 semillas fijas (mazo Rojo, apuesta Blanca, acciones muestreadas de la politica). El modelo final gano el 2,0 % de las partidas (intervalo del 95 %: 0,9-4,3 %), supero 13,7 ciegas de media (mediana 14) y llego al ante 5 en el 68,7 % de las partidas y al ante 8 en el 3,7 %. El modelo final de la fase 2, con las mismas semillas, gano el 1,3 % y supero 12,3 ciegas.

| Checkpoint | Fase | Partidas | Ganadas (IC 95 %) | Ciegas superadas (media / mediana / max) | Ante 3 / 5 / 8 alcanzado | Comodines al final |
|---|---|---|---|---|---|---|
| `s1_000020k` (0,02M pasos) | 1 | 100 | 0,0 % (0,0-3,7 %) | 0,16 / 0 / 1 | 0,0 % / 0,0 % / 0,0 % | 0,0 |
| `s1_final` (0,09M pasos) | 1 | 300 | 0,0 % (0,0-1,3 %) | 2,36 / 2 / 5 | 0,0 % / 0,0 % / 0,0 % | 0,0 |
| `s2_0410k` (0,41M pasos) | 2 | 100 | 0,0 % (0,0-3,7 %) | 9,46 / 11 / 19 | 69,0 % / 36,0 % / 0,0 % | 3,4 |
| `s2_1352k` (1,35M pasos) | 2 | 100 | 0,0 % (0,0-3,7 %) | 11,23 / 12 / 23 | 80,0 % / 49,0 % / 1,0 % | 4,1 |
| `s2_2621k` (2,62M pasos) | 2 | 100 | 0,0 % (0,0-3,7 %) | 12,89 / 14 / 29 | 86,0 % / 61,0 % / 4,0 % | 4,0 |
| `s2_final` (3,95M pasos) | 2 | 300 | 1,3 % (0,5-3,4 %) | 12,31 / 13 / 30 | 84,0 % / 51,3 % / 3,0 % | 4,1 |
| `s3_1229k` (1,23M pasos) | 3 | 100 | 2,0 % (0,6-7,0 %) | 13,74 / 14 / 24 | 87,0 % / 62,0 % / 8,0 % | 4,3 |
| `s3_2458k` (2,46M pasos) | 3 | 100 | 6,0 % (2,8-12,5 %) | 13,42 / 14 / 26 | 80,0 % / 65,0 % / 11,0 % | 3,6 |
| `s3_3686k` (3,69M pasos) | 3 | 100 | 2,0 % (0,6-7,0 %) | 12,92 / 14 / 26 | 83,0 % / 62,0 % / 2,0 % | 4,2 |
| `s3_final` (4,92M pasos) | 3 | 300 | 2,0 % (0,9-4,3 %) | 13,65 / 14 / 26 | 85,3 % / 68,7 % / 3,7 % | 3,8 |

Reparto de decisiones en evaluacion (porcentaje sobre todas las decisiones):

| Accion | Fase 1 | Fase 2 | Fase 3 |
|---|---|---|---|
| jugar (`play`) | 55,8 % | 24,9 % | 25,0 % |
| descartar (`discard`) | 44,2 % | 23,0 % | 19,3 % |
| elegir ciega (`select_blind`) | 0,0 % | 12,1 % | 12,2 % |
| comprar (`buy`) | 0,0 % | 15,1 % | 16,7 % |
| vender (`sell`) | 0,0 % | 4,6 % | 3,9 % |
| rerolear (`reroll`) | 0,0 % | 3,3 % | 2,1 % |
| cerrar tienda (`end_shop`) | 0,0 % | 11,2 % | 11,3 % |
| elegir de sobre (`pack_pick`) | 0,0 % | 5,1 % | 7,0 % |
| saltar sobre (`pack_skip`) | 0,0 % | 0,8 % | 1,4 % |
| usar (`use`) | 0,0 % | 0,0 % | 0,1 % |
| objetivo (`target`) | 0,0 % | 0,0 % | 0,5 % |
| mover (`move`) | 0,0 % | 0,0 % | 0,4 % |

No se han publicado resultados de benchmarks academicos comparativos (tipo Atari o Gym) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamano del repositorio (2,4 GB) agrupa multiples checkpoints de varias fases, no un unico modelo cargado en memoria; el tamano de un checkpoint individual y de la red no se especifica.
- GPU recomendadas: no disponibles. Al tratarse de una politica de RL (no un modelo de lenguaje de miles de millones de parametros), el requisito principal es ejecutar el juego Balatro con el mod de Lovely y comunicar por TCP/JSON local; el coste de inferencia de la politica depende de un tamano de red no indicado.
- Encaje en GPU de consumo: probable pero no confirmado en la informacion disponible; no se publican medidas de memoria.
- Opciones de despliegue: el autor describe el uso via el mod de Lovely con puente TCP/JSON y checkpoints de PyTorch (`.pt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de agente).
- Latencia y throughput: no se publican valores por decision. Los videos del autor indican reproducciones de partidas completas (por ejemplo, fase 3 ganada en 108,1 s a 6x de velocidad de juego, 171 decisiones), lo que refleja tiempo de juego mas que inferencia pura.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Metrica principal publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wwqcleverghost/balatro-ppo` | Agente RL (PPO) para Balatro | Balatro via mod de Lovely (TCP/JSON) | 2,0 % de partidas ganadas; 13,7 ciegas superadas de media (300 semillas) | MIT | Hugging Face, 0 descargas y 0 likes en la informacion disponible |
| `wwqcleverghost/balatro-ppo` (fase 2, `s2_final`) | Version previa del mismo proyecto | Igual, sin tarots ni espectrales | 1,3 % de partidas ganadas; 12,3 ciegas superadas de media (300 semillas) | MIT | Incluido en el mismo repositorio |
| Alternativas para Balatro | no disponible | - | - | - | no disponible |

## Limitaciones y advertencias
- Tasa de exito baja: el modelo final gana solo el 2,0 % de las partidas (IC 95 %: 0,9-4,3 %) y llega al ante 8 en el 3,7 % de los casos; en la mayoria de partidas cae entre los antes 3 y 5 (85,3 % llega al ante 3 y 68,7 % al ante 5).
- Varianza alta en las metricas: el checkpoint `s3_2458k` gano el 6,0 % en 100 partidas (IC 95 %: 2,8-12,5 %), por encima del modelo final, lo que indica diferencias no concluyentes entre checkpoints; el propio autor advierte leer los intervalos y no los numeros sueltos.
- Evaluacion limitada a mazo Rojo y apuesta Blanca: no hay resultados publicados para otros mazos, apuestas superiores ni desafios.
- Acciones poco exploradas o casi no usadas: en la fase 3, `use` (tarots/espectrales) representa el 0,1 % de las decisiones, `target` el 0,5 % y `move` (reordenar comodines) el 0,4 %, por lo que estas capacidades existen pero la politica apenas las aprovecha.
- Dependencia del entorno: requiere Balatro original con el mod de Lovely y el puente TCP/JSON; la evaluacion es determinista por semilla y las metricas no son directamente comparables con otros entornos o versiones del juego.
- Sin informacion sobre sesgos, idiomas ni seguridad: al no ser un modelo de lenguaje, no aplican sesgos linguisticos, pero tampoco se documentan fallos de robustez ante cambios de version del juego o de la interfaz del mod.
- Licencia MIT favorable al uso comercial y a la modificacion, siempre que se conserve el aviso de copyright y la licencia; no se documentan restricciones adicionales de las reglas de uso de Balatro, que son ajenas al repositorio.
- Para produccion o investigacion comparativa, conviene fijar la version del mod y el conjunto de semillas, dado que los resultados publicados dependen de esa configuracion.

## Enlaces
- Hugging Face: https://huggingface.co/wwqcleverghost/balatro-ppo
- Checkpoint final (ruta indicada en la model card): `final/stage3_final_4921k.pt`
- Graficas de evaluacion por checkpoint: https://huggingface.co/wwqcleverghost/balatro-ppo/blob/main/figures/eval_checkpoints.png
- Curvas de entrenamiento: https://huggingface.co/wwqcleverghost/balatro-ppo/blob/main/figures/training_curves.png
- Videos, fase 1:
  - https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage1_ante1_small_blind.mp4
  - https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage1_ante2_boss_gameover.mp4
  - https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage1_full_run_gameover.mp4
- Videos, fase 2:
  - https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage2_ante1_small_blind.mp4
  - https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage2_ante1_boss.mp4
  - https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage2_ante8_boss_win.mp4
  - https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage2_full_run_win.mp4
- Videos, fase 3:
  - https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage3_ante1_small_blind.mp4
  - https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage3_ante1_boss.mp4
  - https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage3_ante8_boss_win.mp4
  - https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage3_full_run_win.mp4
  - https://huggingface.co/wwqcleverghost/balatro-ppo/resolve/main/videos/stage3_typical_ante5_boss_gameover.mp4
- No se encontraron en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
