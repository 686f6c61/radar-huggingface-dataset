# pinkmeme/gpt-oss-20b-decision

## Resumen

`gpt-oss-20b-decision` (nombre interno `G1_x_S2_50_50`) es un ajuste fino del modelo `openai/gpt-oss-20b` desarrollado por el usuario `pinkmeme` para la competicion White Circle Halo, en la pista `ft-gpt-oss` de post-entrenamiento. El modelo convierte el transformer MoE causal original en un modelo de decision bidireccional de un solo paso ("System One"), sustituyendo la cabeza de lenguaje de 201k tokens por una cabeza de lectura de 255 vias que resuelve tareas de eleccion multiple, binarias/abstencion y puntuacion ordinal en una unica pasada hacia adelante.

La arquitectura parte de los 20.335.623.744 parametros del `gpt-oss-20b` (MoE con 3,6B activos, 24 capas, 32 expertos top-4), mantiene las 12 capas locales con ventana deslizante de 128 tokens en modo causal y libera la mascara causal en las 12 capas de atencion global completa, convirtiendolas en bidireccionales. El entrenamiento se realizo sobre 2 GPU NVIDIA B300 con FlashAttention-4 nativo y sinks de atencion entrenables en FP32.

El resultado es un modelo especializado en toma de decisiones y evaluacion de respuestas, no un modelo generativo de proposito general. Su relevancia radica en el pipeline de destilacion cero desde modelos de decision (todos los objetivos provienen de LLM de proposito general y datos etiquetados por humanos), en la calibracion nativa a temperatura 1.0 y en las ganancias medidas sobre el modelo base en los conjuntos OpenDecisions y JevBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (12/24 capas locales causales con ventana W=128, 12/24 capas globales con atencion bidireccional completa), sinks de atencion por cabeza entrenables en FP32 |
| Parametros totales | 20.335.623.744 |
| Parametros activos | 3,6B (MoE, 32 expertos top-4, 24 capas, 64 cabezas Q / 8 cabezas KV, head_dim=64) |
| Longitud de contexto | No especificada en la informacion disponible (evaluaciones realizadas con max_length=4096 y max_length=8192) |
| Tipos de cuantizacion | No disponible (repo publicado en safetensors; el modelo base soporta cuantizaciones estandar de gpt-oss) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mas `readout.safetensors` para la cabeza de decision de 255 vias) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` en su version BF16 (`unsloth/gpt-oss-20b-BF16`) y aplica una atencion hibrida denominada `noncausal_full_attention`: las 12 capas locales mantienen causalidad con ventana deslizante de 128 tokens, mientras que las 12 capas globales pierden la mascara causal y operan de forma completamente bidireccional. Las ablaciones del autor indican que liberar las 24 capas o reiniciar los sinks preentrenados degrada la precision entre 42,5 y 49,0 puntos. La cabeza de lenguaje original se sustituye por una `DecisionReadoutHead` de forma `[255, 2880]` sin sesgo, inicializada desde el `lm_head` y con ranuras separadas para `choice`, `noul` (binario/abstencion) y `score` (ordinal). El entrenamiento usa la plantilla Harmony multi-turno con tokens `<|channel|>` y `<|message|>`, FlashAttention-4 nativo con `padding_free=True` y sinks vivos actualizados en FP32.

La receta final `G1_x_S2_50_50` es una mezcla lineal 50/50 de dos ramas entrenadas por separado. La rama `stage2_soup_raw` combina una epoca completa de ajuste fino (2.514.204 filas descontaminadas, 27.630 pasos, 1,66B tokens, 56,11% con etiquetas suaves) con un SWA de cola coseno de 4 checkpoints y un pulido de 3 ramas (generalista, selectiva Brier y ordinal con mineria de errores) sobre 164.894 filas con 86,90% de etiquetas suaves. La rama `G1_direct_165k` entrena una epoca limpia (1.334 pasos) directamente desde el modelo preentrenado sobre la misma mezcla generalista, preservando conocimiento amplio. La funcion de perdida combina `hybrid_ce`, Brier y EMD ordinal. La politica de destilacion es cero destilacion desde modelos de decision.

## Capacidades

- Toma de decisiones de eleccion multiple en una sola pasada hacia adelante mediante la cabeza de 255 vias.
- Decisiones binarias y de abstencion (`noul`) con calibracion nativa a temperatura 1.0.
- Puntuacion ordinal (`score`) para ratings y evaluaciones graduadas.
- Evaluacion de respuestas y juicio comparativo (JevBench), con estabilidad medida frente a reordenacion de estados del 98,43%.
- Calibracion de probabilidades verificada contra consenso de modelos frontera en conjuntos estrictamente reservados (referencia `OR2`).
- Procesamiento bidireccional de contexto en las capas globales, lo que permite condicionar la decision sobre la secuencia completa de entrada.
- Plantilla de chat Harmony multi-turno (tokens `<|channel|>` y `<|message|>`).
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso; la cabeza de lenguaje original fue reemplazada por la cabeza de decision.

## Casos de uso

- Enrutamiento y clasificacion de tickets de soporte: el modelo puede asignar cada incidencia a una de hasta 255 opciones en una sola pasada, con probabilidades calibradas que permiten fijar umbrales de derivacion a humanos.
- Moderacion de contenido con abstencion: la ranura `noul` permite que el modelo declare incertidumbre en lugar de forzar una etiqueta, util en pipelines donde un falso positivo tiene coste alto.
- Evaluacion automatica de respuestas de LLM (LLM-as-a-judge): la cabeza `score` produce puntuaciones ordinales calibradas, adecuadas para ranking de candidatos en sistemas de evaluacion comparativa.
- Filtrado de datos para entrenamiento: clasificar pares pregunta-respuesta como utiles o descartables antes de incorporarlos a un dataset de ajuste fino, aprovechando la calibracion medida (ECE-15 de 0,0365 en OpenDecisions).
- Encuestas y formularios automatizados: mapear respuestas de texto libre a opciones predefinidas de un cuestionario con una sola inferencia y latencia de aproximadamente 7,8 ms p50 en OpenDecisions.
- Sistemas de recomendacion con feedback ordinal: puntuar items en una escala ordinal (`score`) con intervalos de confianza derivados de las probabilidades calibradas.
- Investigacion en calibracion y decision theory: el modelo sirve como referencia reproducible para estudiar atencion bidireccional hibrida y sinks entrenables en tareas de decision, con informes completos en el directorio `reports/` del repositorio.

## Benchmarks y rendimiento

Resultados verificados a 3 semillas (42, 43, 44), T=1.0, max_length=4096, FlashAttention-4. La fase 2 `A1` es a 1 semilla y 450 pasos.

| Modelo | OD Acc (%) | OD CC-Acc (%) | OD NLL | OD ECE-15 | OD Cov@5%Err | JB Acc (%) | JB CC-Acc (%) | JB NLL | JB ECE-15 | JB Flip | p50 Latencia OD/JB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stage-0 Base (`gpt-oss-20b`, causal) | 65,26 | 49,25 | 1,0226 | 0,1505 | 23,85% | 86,27 | 79,60 | 0,4006 | 0,0645 | 5,66% | 8,32 / 7,16 ms |
| Phase 2 `A1` (12/24 + train_sinks, 450 pasos) | 74,15 | 62,72 | 0,6759 | 0,0754 | 43,37% | 89,32 | 85,32 | 0,2569 | 0,0248 | 4,01% | 7,93 / 6,88 ms |
| Stage-1 SWA (2,51M filas) | 73,81 | 62,48 | 0,6821 | 0,0284 | 19,64% | 89,01 | 84,68 | 0,2982 | 0,0470 | 1,52% | 7,73 / 6,81 ms |
| Stage-2 Soup (`stage2_soup_raw`) | 73,47 | 61,83 | 0,6668 | 0,0468 | 32,10% | 89,16 | 84,73 | 0,2936 | 0,0285 | 1,70% | 7,72 / 6,93 ms |
| Stage-2 B2 (`stage2_b2_raw`) | 73,60 | 61,90 | 0,6594 | 0,0441 | 35,25% | 89,11 | 84,65 | 0,2931 | 0,0360 | 1,95% | 7,66 / 6,87 ms |
| `G1_x_S2_50_50` (final) | 75,64 | 64,88 | 0,6064 | 0,0365 | 43,49% | 89,27 | 84,99 | 0,2799 | 0,0289 | 2,68% | 7,76 / 6,89 ms |

Precision por tipo de pregunta frente al modelo base: en OpenDecisions, `choice` pasa de 68,34% a 76,49% (+8,15), `noul` de 70,31% a 81,74% (+11,43) y `score` de 54,08% a 67,86% (+13,78). En JevBench, `choice` de 88,14% a 89,23% (+1,09), `noul` de 94,62% a 98,18% (+3,56) y `score` de 41,60% a 46,22% (+4,62), con estabilidad State-Shuffle del 98,43%.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 40,7 GB en safetensors BF16, por lo que se necesitan al menos 41 GB de VRAM en BF16; no se publican estimaciones para cuantizaciones de 8 o 4 bits.
- GPU recomendadas: el autor entreno en 2x NVIDIA B300 con FlashAttention-4 nativo; el modelo requiere soporte de FlashAttention-4 para reproducir la configuracion de referencia.
- Cabe en GPU consumer: no en BF16 con las tarjetas actuales de 24 GB o menos; se requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la evaluacion se realizo con el stack propio de Halo y `decision_config.json`.
- Latencia: p50 de 7,76 ms en OpenDecisions y 6,89 ms en JevBench con max_length=4096; no se publican datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OD Acc (%) | JB Acc (%) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `gpt-oss-20b-decision` | 20,3B (3,6B activos) | no disponible | 75,64 | 89,27 | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-20b` (base, causal) | 20,3B (3,6B activos) | no disponible | 65,26 | 86,27 | Apache 2.0 | Hugging Face |
| Modelos de decision comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa publicada es contra el modelo base del que deriva; no se han divulgado resultados frente a otros modelos de decision de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado en decision: no genera texto libre ni codigo, ya que la cabeza de lenguaje original fue sustituida por la `DecisionReadoutHead` de 255 vias.
- Solo soporta ingles; no se documenta cobertura multilingue.
- Riesgo de alucinacion en las etiquetas de decision: las probabilidades estan calibradas, pero la precision en `score` es la mas baja de las tres ranuras (67,86% en OpenDecisions y 46,22% en JevBench).
- La longitud de contexto no esta publicada; las evaluaciones se hicieron con 4096 y 8192 tokens, sin garantia de comportamiento mas alla.
- Requiere FlashAttention-4 y soporte de sinks entrenables en FP32 para reproducir el comportamiento de referencia; otros stacks pueden alterar la calibracion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda los sesgos del `gpt-oss-20b` original y de los datasets de etiquetado, no auditados en la informacion disponible.
- Modelo con cero descargas y cero likes en el momento de la consulta; no hay validacion independiente de los resultados reportados por el autor.
- La fecha de creacion del repositorio (2026-12-06) es posterior a la fecha actual, lo que conviene verificar antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pinkmeme/gpt-oss-20b-decision
- Dataset de entrenamiento: https://huggingface.co/datasets/pinkmeme/gpt-oss-20b-decision-data
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Espejo BF16 del modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
