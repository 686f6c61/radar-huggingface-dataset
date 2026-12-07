# Wolkyen/Pluto-Decide-GGUF

## Resumen

Pluto Decide es un modelo de clasificación y toma de decisiones desarrollado por Wolkyen, construido como un fine-tuning de LiquidAI/LFM3-1.7B, un transformer de 1.728 millones de parámetros. El modelo implementa un protocolo denominado `pplx-decider` que permite resolver tareas de elección entre 2 y 5 opciones (`choice`), decisiones booleanas (`noul`) y puntuaciones ordenadas (`score`) mediante una lectura calibrada de los logits de los códigos de respuesta `A` a `E` en una sola pasada.

La propuesta diferencial es la simplicidad operativa: en lugar de generar texto libre y parsearlo, el modelo expone probabilidades calibradas directamente sobre los tokens de respuesta, lo que reduce la latencia y elimina la ambigüedad del post-procesado. El repositorio GGUF incluye ocho variantes de cuantización (BF16, F16, Q8_0, Q4_K_M, Q4_0, IQ3_M, IQ3_XS y NVFP4) con una matriz de importancia (`imatrix`) compartida y una plantilla ChatML embebida con prefijo de etiquetas think no activo.

Es relevante para desarrolladores que necesitan un componente de decisión determinista y ligero dentro de pipelines de agentes o sistemas de enrutamiento, donde un modelo de 1.7B cuantizado a 4 bits puede ejecutarse en GPU de consumo con throughput superior a 200 tok/s de generación según las mediciones del autor. El modelo está orientado exclusivamente al inglés y su licencia es LFM1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM3-1.7B), fine-tuning para clasificación |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los benchmarks usan `-c 1024`) |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q4_K_M, Q4_0, IQ3_M, IQ3_XS, NVFP4 (linea principal); Flash_IQ3_XS, Flash_IQ2_XS, Flash_IQ1_M (linea Flash) |
| Idiomas soportados | en (inglés) |
| Licencia | LFM1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (safetensors BF16 en el repo base `Wolkyen/Pluto-Decide`) |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B de LiquidAI y se afina como clasificador de decisión. La innovación principal no reside en la arquitectura de red sino en el protocolo de inferencia: las preguntas se estructuran con campos `State:`, `Question:` y `Options:`, y el modelo emite un único token correspondiente al código de respuesta (`A`–`E`, IDs de token 41–45). Las probabilidades se leen directamente de los logits del siguiente token con una temperatura de calibración de 2.27, o bien se ejecuta generación determinista de un solo token (`n_predict: 1`, `temp: 0`).

Las cuantizaciones Q8_0 a IQ3_XS y las tres variantes Flash se generaron con una matriz de importancia compartida (`Pluto-Decide.imatrix`) y llevan embebida una plantilla ChatML con prefijo de etiquetas think no activo y un system prompt de decisión. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de decisión con 2 a 5 opciones (`choice`) mediante lectura de logits calibrados sobre códigos `A`–`E`.
- Decisión booleana con probabilidad (`noul`).
- Puntuación ordenada en 2 a 5 niveles (`score`).
- Generación determinista de un solo token para respuestas reproducibles.
- Compatibilidad con el protocolo `pplx-decider` y prompts estructurados `State:` / `Question:` / `Options:`.
- Lectura de probabilidad calibrada a temperatura 2.27 sobre los logits de respuesta.
- Soporte de plantilla ChatML embebida en los GGUF cuantizados.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Enrutamiento de consultas en pipelines de agentes: dado un estado y un conjunto de rutas posibles (2–5), el modelo devuelve la ruta más probable leyendo los logits de `A`–`E`, lo que permite integrarlo como nodo de decisión sin parseo de texto.
- Moderación y clasificación de contenido: uso de la tarea `score` para asignar niveles ordenados de riesgo o severidad sobre textos entrantes en inglés.
- Triaje de tickets de soporte: clasificación `choice` entre categorías predefinidas (facturación, técnico, cuenta, etc.) con la probabilidad calibrada como señal de confianza para escalado humano.
- Clasificación temática de documentos: los benchmarks del autor sobre `dbpedia_14` muestran precisión del 100% en varias cuantizaciones, lo que lo hace adecuado para etiquetado de tópicos en corpus ingleses.
- Preguntas de opción múltiple en sistemas educativos o de evaluación: la tarea `choice` con 4–5 opciones cubre directamente este formato, con resultados medidos sobre ARC-Challenge y CommonsenseQA.
- Filtros booleanos en pipelines de datos: la tarea `noul` permite descartar o aceptar registros con una probabilidad calibrada, útil en deduplicación o control de calidad.
- Componente de decisión en entornos con recursos limitados: las variantes IQ3_XS y Flash caben en GPU de consumo y mantienen más de 200 tok/s de generación según el autor.

## Benchmarks y rendimiento

Evaluación del autor sobre 120 preguntas retenidas (3 temas × 4 recuentos de opciones × 10 preguntas), precisión global:

| Modelo | Global (120) | Commonsense (40) | Science QA (40) | Topic Class. (40) |
|---|---|---|---|---|
| BF16 Safetensors | 85,00% | 80,00% | 80,00% | 95,00% |
| BF16 GGUF | 83,33% | 75,00% | 80,00% | 95,00% |
| F16 GGUF | 82,50% | 75,00% | 80,00% | 92,50% |
| Q8_0 | 87,50% | 77,50% | 85,00% | 100,00% |
| Q4_K_M | 87,50% | 77,50% | 85,00% | 100,00% |
| Q4_0 | 87,50% | 80,00% | 82,50% | 100,00% |
| NVFP4 | 80,00% | 75,00% | 72,50% | 92,50% |
| IQ3_M | 87,50% | 85,00% | 77,50% | 100,00% |
| IQ3_XS | 89,17% | 87,50% | 80,00% | 100,00% |
| Flash_IQ3_XS | 87,50% | 87,50% | 75,00% | 100,00% |
| Flash_IQ2_XS | 76,67% | 67,50% | 62,50% | 100,00% |
| Flash_IQ1_M | 59,17% | 55,00% | 37,50% | 85,00% |

Velocidad medida en NVIDIA GeForce RTX 3060 (12 GB) con `llama-bench`:

| Modelo | Prefill pp512 (tok/s) | Generación tg128 (tok/s) |
|---|---|---|
| BF16 GGUF | 5858,30 | 89,49 |
| F16 GGUF | 8159,21 | 90,06 |
| Q8_0 | 9070,97 | 153,96 |
| Q4_K_M | 8271,76 | 222,59 |
| Q4_0 | 8518,36 | 241,67 |
| NVFP4 | 6425,91 | 157,81 |
| IQ3_M | 7959,34 | 202,70 |
| IQ3_XS | 8093,95 | 204,35 |
| Flash_IQ3_XS | 8181,23 | 212,72 |
| Flash_IQ2_XS | 6961,58 | 200,67 |
| Flash_IQ1_M | 6902,32 | 237,75 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: las variantes Q4 rondan los 1,1–1,2 GB de pesos; IQ3_XS e IQ3_M son aún menores; BF16 y F16 ocupan aproximadamente 3,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más para cuantizaciones de 4 bits; RTX 3060 12 GB es la referencia medida por el autor.
- Cabe en GPU de consumo: sí, todas las variantes caben en tarjetas de 4–8 GB (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp (referencia del autor con `-ngl 99 -fa on -ctk q8_0 -ctv q8_0`), Ollama y cualquier runtime compatible con GGUF; el repo base safetensors requiere vLLM o TGI.
- Latencia y throughput: en RTX 3060, Q4_0 alcanza 241,67 tok/s de generación y 8518,36 tok/s de prefill; las variantes Flash IQ1_M e IQ2_XS superan los 200 tok/s de generación con menor precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pluto Decide (este) | 1,73B | no disponible | Clasificación por logits A–E | LFM1.0 | GGUF + safetensors |
| LiquidAI/LFM3-1.7B (base) | 1,73B | no disponible | Generación de texto general | LFM1.0 | safetensors |
| Modelos de decisión tipo pplx-decider | no disponible | no disponible | Protocolo de decisión | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos frente a alternativas de la misma categoría de clasificación por logits.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; su uso en castellano u otros idiomas no está respaldado por datos.
- Las cuantizaciones extremas (Flash_IQ2_XS, Flash_IQ1_M) degradan notablemente la precisión: IQ1_M cae al 59,17% global y al 37,50% en Science QA.
- El benchmark del autor se limita a 120 preguntas retenidas, lo que implica alta varianza en las estimaciones por celda (10 preguntas por celda).
- La lectura de logits depende de la temperatura de calibración 2.27; usarla fuera de ese valor invalida las probabilidades.
- El protocolo asume un formato estricto de prompt (`State:` / `Question:` / `Options:`); desviarse puede producir respuestas fuera del conjunto `A`–`E`.
- Riesgo de alucinación en la generación de texto libre: el modelo está afinado para emitir un único token, no para conversación abierta.
- Licencia LFM1.0: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a entradas adversarias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Wolkyen/Pluto-Decide-GGUF
- Pesos base safetensors: https://huggingface.co/Wolkyen/Pluto-Decide
- Línea Flash GGUF: https://huggingface.co/Wolkyen/Pluto-Decide-Flash-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Sitio del autor: https://wolkyen.com
