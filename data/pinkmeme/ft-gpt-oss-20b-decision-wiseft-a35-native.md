# pinkmeme/ft-gpt-oss-20b-decision-wiseft-a35-native

## Resumen

`ft-gpt-oss-20b-decision-wiseft-a35-native` es un ajuste fino del modelo `openai/gpt-oss-20b` desarrollado por el usuario `pinkmeme` (equipo liderado por `@rmnigm`) para la competicion White Circle Halo, en la pista `ft-gpt-oss` de post-entrenamiento. El modelo convierte el LLM base, un transformer MoE de 20.335 millones de parametros totales (3.600 millones activos), en un modelo de decision de un solo paso ("System One") capaz de resolver tareas de eleccion multiple, clasificacion binaria con abstencion y puntuacion ordinal en una unica pasada forward.

La innovacion principal es la atencion hibrida: mantiene la mascara causal en las 12 capas de atencion local de ventana deslizante (W=128) y la elimina en las 12 capas de atencion global, logrando atencion bidireccional completa donde importa. El modelo sustituye la cabeza `lm_head` de vocabulario de 201k tokens por una cabeza de lectura de decision de 255 vias (`DecisionReadoutHead`, forma `[255, 2880]`), y conserva los sumideros de atencion por cabeza entrenables en FP32.

Es relevante porque demuestra que un modelo MoE de 20B puede reorientarse de generacion de texto a toma de decisiones estructurada con calibracion nativa (temperatura T=1.0) y latencias muy bajas (del orden de 7-8 ms p50), sin destilacion de modelos de decision. El checkpoint final es una mezcla lineal 50/50 de dos ramas de ajuste fino completo, y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt_oss) con atencion hibrida: 12/24 capas locales causales (W=128) y 12/24 capas globales bidireccionales |
| Parametros totales | 20.335.623.744 |
| Parametros activos | 3.600 millones (MoE, 32 expertos, top-4) |
| Longitud de contexto | No disponible de forma explicita; evaluado con `max_length=4096` y hasta `8192` en OOD |
| Tipos de cuantizacion | No disponible (repo en safetensors, presumiblemente BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`readout.safetensors` para la cabeza de decision) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` en su espejo BF16 `unsloth/gpt-oss-20b-BF16`. La arquitectura base es un MoE de 24 capas con 32 expertos y top-4, 64 cabezas de consulta y 8 de clave/valor, `head_dim=64` y sumideros de atencion aprendidos por cabeza. El ajuste introduce atencion hibrida (`noncausal_full_attention`): las 12 capas locales mantienen causalidad con ventana deslizante de 128 tokens, mientras que las 12 capas globales pasan a atencion bidireccional completa. Los ablations del autor indican que levantar la mascara en las 24 capas o reiniciar los sumideros preentrenados degrada la precision entre 42,5 y 49,0 puntos. Se usa FlashAttention-4 nativo de Blackwell con `padding_free=True` y sumideros entrenables en FP32.

El entrenamiento se realizo en 2 GPU NVIDIA B300 con perdida `hybrid_ce` + Brier + EMD ordinal, sin destilacion de modelos de decision (los datos sinteticos y las etiquetas suaves provienen de LLM de proposito general y datasets etiquetados por humanos). La receta final combina dos ramas: una rama de escala y robustez (`stage2_soup_raw`) entrenada sobre 2.514.204 filas descontaminadas (27.630 pasos, 1,66B tokens, 56,11% con etiquetas suaves) mas un pulido de tres ramas sobre 164.894 filas (86,90% suaves), y una rama generalista sin olvido (`G1_direct_165k`) entrenada directamente desde el modelo preentrenado sobre el mismo conjunto de 164.894 filas. El checkpoint final es la media lineal 50/50 de ambas ramas. Se emplea la plantilla de chat oficial Harmony multi-turno.

## Capacidades

- Toma de decisiones de eleccion multiple en una sola pasada forward mediante la cabeza de 255 vias (slot `choice`).
- Clasificacion binaria con opcion de abstencion (slot `noul`).
- Puntuacion ordinal o rating (slot `score`).
- Calibracion nativa con temperaturas limpias a T=1.0 verificada contra consenso frontier en held-out.
- Procesamiento de contexto multi-turno mediante la plantilla Harmony (`<|channel|>` / `<|message|>`).
- Estabilidad ante reordenacion de opciones (flip rate del 2,68% en OpenDecisions y 1,52% en Stage-1 SWA).
- No soporta generacion de texto libre: la cabeza de vocabulario fue sustituida por la de decision.
- Soporte de tool calling, agentes, vision o audio: no disponible.

## Casos de uso

- Enrutamiento de decisiones en pipelines de moderacion: dado un conjunto de opciones discretas, el modelo elige la categoria adecuada en una unica pasada con latencia de ~7,8 ms p50, adecuado para clasificacion de alto volumen.
- Sistemas de votacion o consenso automatizado: el slot `choice` permite agregar preferencias sobre opciones presentadas, con calibracion ECE-15 de 0,0365 que facilita umbrales de confianza fiables.
- Deteccion de abstención en clasificadores de produccion: el slot `noul` (98,18% de precision en JevBench) permite derivar a revision humana cuando el modelo no dispone de evidencia suficiente.
- Puntuacion ordinal en encuestas o evaluacion de calidad: el slot `score` (67,86% en OpenDecisions) sirve para asignar ratings graduados sobre respuestas o contenidos.
- Evaluacion automatizada de respuestas de LLM: el modelo puede actuar como juez de eleccion multiple sobre pares de respuestas, con bajo sesgo de orden (flip rate 2,68%).
- Filtrado de candidatos en sistemas de recomendacion o busqueda: seleccion entre opciones discretas presentadas en el prompt, aprovechando la ventana de contexto para incluir historial multi-turno.
- Clasificacion robusta ante reformulaciones: la atencion bidireccional en capas globales y la estabilidad ante reordenacion lo hacen adecuado para entornos donde las opciones llegan en orden variable.

## Benchmarks y rendimiento

Resultados verificados del autor (3 semillas 42, 43, 44, T=1.0, `max_length=4096`, FlashAttention-4):

| Modelo | OD Acc (%) | OD CC-Acc (%) | OD NLL | OD ECE-15 | OD Cov@5%Err | JB Acc (%) | JB CC-Acc (%) | JB NLL | JB ECE-15 | JB Flip | p50 Latencia (OD / JB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stage-0 Base (causal) | 65,26 | 49,25 | 1,0226 | 0,1505 | 23,85% | 86,27 | 79,60 | 0,4006 | 0,0645 | 5,66% | 8,32 / 7,16 ms |
| Phase 2 A1 (12/24 + train_sinks) | 74,15 | 62,72 | 0,6759 | 0,0754 | 43,37% | 89,32 | 85,32 | 0,2569 | 0,0248 | 4,01% | 7,93 / 6,88 ms |
| Stage-1 SWA | 73,81 | 62,48 | 0,6821 | 0,0284 | 19,64% | 89,01 | 84,68 | 0,2982 | 0,0470 | 1,52% | 7,73 / 6,81 ms |
| Stage-2 Soup | 73,47 | 61,83 | 0,6668 | 0,0468 | 32,10% | 89,16 | 84,73 | 0,2936 | 0,0285 | 1,70% | 7,72 / 6,93 ms |
| Stage-2 B2 | 73,60 | 61,90 | 0,6594 | 0,0441 | 35,25% | 89,11 | 84,65 | 0,2931 | 0,0360 | 1,95% | 7,66 / 6,87 ms |
| G1_x_S2_50_50 (final) | 75,64 | 64,88 | 0,6064 | 0,0365 | 43,49% | 89,27 | 84,99 | 0,2799 | 0,0289 | 2,68% | 7,76 / 6,89 ms |

Precision por tipo de pregunta (final vs base): OpenDecisions `choice` 68,34% → 76,49%, `noul` 70,31% → 81,74%, `score` 54,08% → 67,86%; JevBench `choice` 88,14% → 89,23%, `noul` 94,62% → 98,18%, `score` 41,60% → 46,22%, estabilidad State-Shuffle 98,43%. El autor reporta ademas evaluacion OOD publica de Decision Index 0.4.1 con `max_length=8192` y cero truncamiento sobre 15 conjuntos, sin cifras detalladas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; un modelo de 20,3B parametros en BF16 requiere aproximadamente 40 GB de VRAM, y en cuantizacion de 8 bits alrededor de 20-22 GB.
- GPU recomendadas: NVIDIA B300 (usadas en entrenamiento); para inferencia BF16 se requieren GPUs de 40 GB o mas (A100 40/80 GB, H100, H200, B200).
- Cabe en GPU consumer: en BF16 no cabe en RTX 4090 (24 GB); en cuantizaciones de 8 o 4 bits podria caber, aunque el repo solo distribuye safetensors y no se confirman versiones GGUF.
- Opciones de despliegue: el autor menciona `flash_attention_4` con `padding_free=True`; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: p50 de 7,76 ms en OpenDecisions y 6,89 ms en JevBench segun el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ft-gpt-oss-20b-decision-wiseft-a35-native | 20,3B (3,6B activos) | no disponible (evaluado a 4096/8192) | Decision de eleccion multiple, binaria y ordinal | Apache-2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,3B (3,6B activos) | no disponible | Generacion de texto, razonamiento, codigo | Apache-2.0 | Hugging Face |
| Modelos de clasificacion tipo encoder (p. ej. DeBERTa) | 0,1-1,5B | 512-1024 tokens | Clasificacion supervisada | MIT/Apache-2.0 | Hugging Face |

La comparacion con el modelo base es directa: sobre OpenDecisions, el ajuste eleva la precision del 65,26% al 75,64% y reduce el NLL de 1,0226 a 0,6064, a costa de perder la capacidad de generacion de texto. Frente a clasificadores encoder, el modelo ofrece contexto mucho mayor y razonamiento multi-turno, pero con mayor coste computacional. No se dispone de comparaciones con otros modelos de decision de la misma competicion.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No genera texto libre: la cabeza `lm_head` fue reemplazada por la de decision, por lo que no sirve como LLM conversacional.
- Riesgo de alucinacion en el sentido de asignar alta confianza a opciones incorrectas; la calibracion ECE-15 de 0,0365 es buena pero no perfecta.
- Sesgos heredados del modelo base `gpt-oss-20b` y del dataset de ajuste; no se documentan analisis de sesgo especificos.
- El modelo fue entrenado para la competicion White Circle Halo; su generalizacion fuera de los dominios de OpenDecisions y JevBench no esta verificada.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repo ocupa 40,7 GB y solo distribuye safetensors; no hay versiones cuantizadas oficiales, lo que limita el despliegue en hardware consumer.
- La configuracion requiere FlashAttention-4 nativo de Blackwell; en GPUs anteriores puede no ser compatible sin adaptaciones.
- No se documentan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no realiza esas tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pinkmeme/ft-gpt-oss-20b-decision-wiseft-a35-native
- Dataset de entrenamiento: https://huggingface.co/datasets/pinkmeme/gpt-oss-20b-decision-data
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Espejo BF16 del base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Repositorio Halo: https://github.com/whitecircle/halo
