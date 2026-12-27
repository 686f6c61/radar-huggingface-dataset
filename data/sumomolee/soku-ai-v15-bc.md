# SumomoLee/soku-ai-v15-bc

## Resumen

soku-ai-v15-bc es un conjunto de checkpoints de un agente entrenado por imitacion (behavior cloning) para el juego de lucha Touhou 12.3 Hisoutensoku ("Mushin / 无心"). Lo publica el usuario SumomoLee en Hugging Face y deriva del repositorio upstream Yidhar/soku-ai (rama v15, commit 23c5b5e). El modelo actua como politico de juego para los 20 personajes del juego: consume el estado del juego (tablas exportadas de soku-v15-tables) y predice las acciones de mando (stick, botones de ataque, guardia, cartas de sistema o skill).

No es un modelo de lenguaje: es una red neuronal PyTorch (la clase ActorV15 del proyecto upstream) entrenada sobre el dataset Yidhar/soku-replays-pro, con 1,77 mil millones de filas totales y 1.667 millones de filas de entrenamiento procedentes de 84 bloques y 164.596 "seats" de partidas. El repo ocupa 1,1 GB e incluye dos generaciones de checkpoints: v15.net.1 (cinco epocas de preentrenamiento base) y v15.net.2 (una epoca extra con claves v15, recomendada).

Es relevante como ejemplo reproducible de clonacion de conducta a gran escala para un juego de lucha 2D con observaciones parciales y espacio de acciones discreto, con metricas de validacion detalladas (NLL, precision por tipo de accion, tasas de cambio de direccion, duracion de guardia y pruebas de "belief gates" de comportamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal PyTorch (ActorV15, repositorio Yidhar/soku-ai rama v15); detalles de capas no disponibles |
| Parametros totales | no disponible (cada checkpoint epoch.pt pesa 170 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de control por estado, no modelo de contexto de texto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento bf16) |
| Idiomas soportados | no disponibles (no aplica; modelo de control de juego) |
| Licencia | other (terminos del dataset y proyecto upstream) |
| Formato de pesos | `.pt` (PyTorch state_dict), con SHA256SUMS para verificacion |

## Arquitectura y entrenamiento

El modelo implementa el actor V15 del proyecto Yidhar/soku-ai, disenado para observar el estado de Hisoutensoku y emitir acciones de mando (direccion, botones de ataque cuerpo a cuerpo y proyectil, guardia, cartas). La model card no detalla la arquitectura interna de la red; solo indica que los checkpoints son 100% compatibles a nivel de `state_dict` con el ActorV15 upstream y que v15.net.1 puede cargarse en v15.net.2 mediante `soku_ai.bc_v15.upgraded()`. El campo "Belief Gates" en la evaluacion sugiere que la red incorpora capas o cabezas orientadas a estimar variables latentes del estado (posicion, intencion, distancia de ataque), pero no se especifica su diseno.

El entrenamiento se realizo en 8 GPU NVIDIA B300 con `bf16` y `torch.compile`. Batch global de 1280 (160 columnas por tarjeta), `chunk=128` y 10.174 pasos por epoca sobre 155.138 seats de entrenamiento y 200 seats reservados para validacion. La fase 1 (v15.net.1) duro 5 epocas (50.870 pasos) con LR 9e-4 y warmup 600, en 69 minutos, con mediana de 2,93 millones de filas/s (pico 3,34 M/s). La fase 2 (v15.net.2) anadio una epoca de continuacion desde v15.net.1/epoch5.pt con LR 6e-4 y warmup 300, en 25,7 minutos y 11 validaciones completas de 200 seats, con mediana de 2,84 M filas/s (pico 3,12 M/s). No se menciona uso de RLHF ni DPO: es clonacion de conducta supervisada sobre replays, con funcion de perdida compuesta (NLL y precision por tipo de accion).

## Capacidades

- Prediccion de acciones de control para los 20 personajes de Touhou 12.3 Hisoutensoku: stick (`acc_stick`), botones de ataque (`acc_chord`) y guardia (`acc_hold`).
- Estimacion de estado futuro del juego: reduce el MAE de posicion frente a extrapolacion lineal en t+0 (57,9% / 56,0% en X/Y), t+8 (55,6% / 54,5%) y t+16 (52,3% / 50,7%).
- Reproduccion de patrones humanos: tasa de cambio de direccion (`new_direction`) de 0,2289 frente a 0,2292 humana en todas las situaciones; en "time up" 0,3674 frente a 0,3685; tras un evento 0,0607 frente a 0,0600.
- Distribucion de duraciones de guardia alineada con la humana (conteos por duracion 1, 2, 3, 4, 5, 6, 8).
- Superacion de 6 criterios de comportamiento ("Belief Gates"): melee en 8 frames (0,881), preferencia por ataque bajo (0,907), primer golpe melee frente a bloqueo (0,880), robe mientras se guarda (0,983), ataque spell fuera de combo (0,983), otras cartas de sistema o skill (0,970).
- Inferencia en vivo y self-play mediante `soku_ai.play_v15.LiveNet(net, char)`.
- Compatibilidad de `state_dict` entre v15.net.1 y v15.net.2, con carga automatica via `upgraded()`.
- No soporta generacion de texto, tool calling, agentes multimodales, vision ni audio.

## Casos de uso

- Self-play para investigacion: cargar `v15.net.2/epoch1.pt` en `LiveNet` y generar partidas del modelo contra si mismo o contra bot scripts, para estudiar estrategias emergentes y recopilar nuevos replays.
- Entrenamiento por refuerzo posterior: usar el checkpoint como politica inicial en algoritmos de RL (e.g. PPO) sobre el juego, evitando exploracion aleatoria desde cero.
- Evaluacion automatizada de jugadores humanos: comparar decisiones de un replay humano con la distribucion predicha por el modelo para detectar patrones inusuales o errores.
- Benchmark de clonacion de conducta en juegos con observacion parcial: usar el modelo y sus metricas publicadas (`acc_stick`, `acc_chord`, `acc_hold`, NLL, belief gates) como referencia para nuevos experimentos.
- Agente de demostracion o exhibicion: implementar modos de exhibicion o torneos contra el bot integrado del juego, aprovechando que el modelo predice acciones para los 20 personajes.
- Analisis de trayectorias: emplear sus predicciones de posicion futura (reduccion de MAE frente a extrapolacion lineal) como componente de un predictor de trayectorias dentro de herramientas de analisis de replays.
- Generacion de datos sinteticos: producir replays nuevos del agente para ampliar el dataset de entrenamiento y reentrenar iterativamente.

## Benchmarks y rendimiento

Metricas de validacion sobre 200 seats reservados y 553.108 decisiones:

| Checkpoint | Paso | Val NLL | acc_stick | acc_chord | acc_hold | Belief Gates |
|---|---:|---:|---:|---:|---:|:---:|
| v15.net.1/epoch1.pt | 10.174 | 2,2107 | 73,41% | 91,09% | 54,57% | 5 / 6 |
| v15.net.1/epoch2.pt | 20.348 | 2,1637 | 74,25% | 91,34% | 54,98% | 5 / 6 |
| v15.net.1/epoch3.pt | 30.522 | 2,1293 | 74,99% | 91,49% | 55,29% | 6 / 6 |
| v15.net.1/epoch4.pt | 40.696 | 2,1085 | 75,36% | 91,58% | 55,52% | 6 / 6 |
| v15.net.1/epoch5.pt | 50.870 | 2,1042 | 75,38% | 91,62% | 55,59% | 6 / 6 |
| v15.net.2/epoch1.pt | +10.174 | 1,7467 | 86,88% | 93,52% | 56,10% | 6 / 6 |

Detalles adicionales del checkpoint recomendado:

- Tasa de cambio de direccion (humano, modelo): global `[0,2292, 0,2289]`; en "time up" `[0,3685, 0,3674]`; tras un evento `[0,0600, 0,0607]`.
- NLL por personaje: rango 1,566 - 1,936 para los 20 personajes.
- MAE de posicion frente a extrapolacion lineal: X/Y en t+0 57,9% / 56,0%; t+8 55,6% / 54,5%; t+16 52,3% / 50,7%.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- Entrenamiento: 8 GPU NVIDIA B300, `bf16`, `torch.compile`. Tiempo: 69 min para 5 epocas (fase 1) y 25,7 min por epoca adicional (fase 2). No se publica consumo exacto de VRAM.
- Inferencia: cada checkpoint.pt pesa 170 MB, por lo que el uso de VRAM en inferencia es bajo (cabe en cualquier GPU consumer, incluso sin cuantizacion). No se especifica VRAM exacta.
- GPU recomendadas: para entrenamiento, B300 (segun la model card); para inferencia en vivo, cualquier GPU con PyTorch bf16, incluidas RTX 30/40/50 o incluso CPU.
- Opciones de despliegue: inferencia via el paquete Python `soku_ai` (rama v15) y `LiveNet`, con carga desde Hugging Face mediante `hf_hub_download`; no hay formatos GGUF, ONNX, vLLM, llama.cpp ni Ollama disponibles.
- Latencia y throughput: se reporta throughput de entrenamiento (mediana 2,93 M filas/s en fase 1 y 2,84 M filas/s en fase 2); no se publica latencia de inferencia en partida.
- Almacenamiento: repo de 1,1 GB (contiene varios checkpoints de 170 MB + logs + SHA256SUMS).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la misma categoria (bots de clonacion de conducta para Hisoutensoku). Se indica "no disponible" para comparativa cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| literature: no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

A nivel cualitativo, dentro del propio proyecto el checkpoint comparable mas directo es v15.net.1/epoch5.pt (mismo autor, mismo dataset), con Val NLL 2,1042 y acc_stick 75,38% frente a 1,7467 y 86,88% de v15.net.2/epoch1.pt; v15.net.2/epoch1.pt es por tanto la opcion recomendada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser clonacion de conducta, hereda los sesgos y estilos de los jugadores humanos del dataset `Yidhar/soku-replays-pro`; su comportamiento se apartara de lo optimo si los replays no cubren situaciones concretas.
- Riesgo de sobreajuste/colapso en distribuciones fuera de la observada: aunque el NLL baja de 2,1042 a 1,7467, las estimaciones de posicion solo mejoran un 50-58% frente a extrapolacion lineal, y no hay benchmarks de rendimiento en partida (victorias/derrotas) publicados.
- Limitaciones de uso: el modelo esta entrenado exclusivamente para los 20 personajes de Touhou 12.3 Hisoutensoku; no generaliza a otros juegos ni a tareas de texto, vision o audio.
- Restricciones de licencia: licencia "other", con terminos no detallados; el modelo deriva de `Yidhar/soku-replays-pro` (tambien "other") y de `Yidhar/soku-ai`, por lo que debe respetarse los terminos del dataset y del proyecto upstream antes de uso comercial o redistribucion.
- Caveats para produccion: la carga de checkpoints requiere el paquete upstream `soku_ai` (rama v15, commit 23c5b5e) y compatibilidad de `state_dict`; no hay versiones cuantizadas ni serializadas para despliegue ligero; los ficheros `latest.pt` con estado del optimizador se omitieron intencionadamente.
- No se publican resultados de benchmarks estandar ni metricas de winrate de partidas, por lo que la calidad de juego real solo puede comprobarse ejecutando `LiveNet`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SumomoLee/soku-ai-v15-bc
- Dataset de entrenamiento: https://huggingface.co/datasets/Yidhar/soku-replays-pro
- Dataset de tablas del juego: https://huggingface.co/datasets/Yidhar/soku-v15-tables
- Repositorio upstream (rama v15): https://github.com/Yidhar/soku-ai/tree/v15
- Pull request de optimizacion: https://github.com/Yidhar/soku-ai/pull/2
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
