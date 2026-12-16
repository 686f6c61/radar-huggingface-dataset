# PurpleYoba/qwen4-35b-a3b-uncensored-gsq-rco-iq3-s

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta ficha corresponde a una variante derivada publicada por PurpleYoba: una versión "uncensored" (abliterated) del checkpoint cuantizado GSQ-RCO IQ3_S de ISTA-DASLab, en la que se han eliminado las direcciones de rechazo (refusal directions) de las capas 1 a 39 mediante una receta de edición de pesos publicada por WaveCut.

El modelo base emplea una arquitectura híbrida que combina 10 capas de atención clásica con 29 capas de atención lineal (SSM), lo que reduce el coste computacional en contextos largos. La variante aquí descrita mantiene intactos los expertos enrutados con codebooks aprendidos de GSQ, los routers, los embeddings y la cabeza MTP; solo se modifican las matrices de salida de cada capa (`attn_output` y `ssm_out`) para invertir su proyección sobre las direcciones de rechazo.

Su relevancia radica en que demuestra que es posible eliminar el comportamiento de rechazo en un modelo MoE cuantizado de 35B sin degradar de forma apreciable el rendimiento en benchmarks (MMLU, GSM8K, SecEval) ni la perplejidad en WikiText-2, a cambio de un ligero incremento en la deriva (KL) respecto al original. Es un caso de estudio útil para investigadores interesados en edición de pesos, seguridad de modelos y despliegue de modelos abliterated en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 10 capas de atención clásica + 29 capas de atención lineal (SSM), con cabeza MTP |
| Parametros totales | 35B (según nombre del modelo y model card; alcance sin verificar) |
| Parametros activos | ~3B (según nombre del modelo y model card; alcance sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (este archivo), IQ3_XXS (referencia de WaveCut); matrices modificadas almacenadas en Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La arquitectura combina 10 capas de atención clásica con 29 capas de atención lineal (SSM), una configuración híbrida que reduce el coste de atención en secuencias largas. Incluye una cabeza MTP (Multi-Token Prediction) que, según la model card, corresponde a la actualización de Qwen del 7 de diciembre de 2026 tal como la distribuye ISTA-DASLab.

La variante de PurpleYoba aplica una receta de abliteración publicada por WaveCut para el motor NInfer. Para cada capa de las 1 a 39, se toma la matriz que escribe la salida de la capa en el residual stream (`attn_output` en las 10 capas de atención y `ssm_out` en las 29 capas de atención lineal) y se transforma como W − 2.5·DᵀD·W, donde D contiene tres direcciones ortonormales de rechazo por capa obtenidas de alesha-pro (`dir-NHT-gs.npz`, revisión `59f77ab1`). El factor 2.5 se eligió mediante un barrido: con 1 el modelo seguía rechazando y con 3 la deriva aumentaba. Las 39 matrices modificadas se almacenan en Q8_0; el resto de tensores (expertos enrutados con codebooks GSQ, routers, embeddings y cabeza MTP) se conservan byte a byte respecto al archivo de ISTA-DASLab. Durante la construcción se verificó que la salida de cada matriz modificada a lo largo de las tres direcciones es −1.5 veces la original (tamaño permitido 1.4–1.6, coseno máximo −0.99) y que el cambio queda por debajo del 25 % de la norma de la matriz (WaveCut reporta ~10 %).

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational` en los metadatos).
- Razonamiento con modo "thinking" configurable: la evaluación reporta resultados con thinking off y con effort high.
- Razonamiento matemático (GSM8K) y conocimientos generales (MMLU).
- Conocimiento de seguridad informática (SecEval, 150 preguntas de seguridad).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: comportamiento "uncensored" mediante eliminación de direcciones de rechazo en capas 1–39; cabeza MTP para decodificación especulativa (desactivada en la evaluación, "MTP off").
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Investigación en seguridad de modelos: el archivo permite estudiar empíricamente el efecto de eliminar direcciones de rechazo en un MoE cuantizado, comparando refusals, perplejidad y deriva KL frente al checkpoint original de ISTA-DASLab. Es adecuado porque incluye `build-record.json` y `build-tensors.json` con trazabilidad por sha256 de cada tensor modificado.
- Evaluación de técnicas de abliteración: investigadores que comparan recetas (WaveCut, Cyber-Frost, Heretic) pueden usar este archivo como punto de referencia "sin actualización posterior" frente a la variante con Cyber-Frost (`cyber-lora-gsq-rco-iq3-s`), que según la model card pasa todas las comprobaciones.
- Despliegue local en llama.cpp: al ser un GGUF IQ3_S de 35B MoE con ~3B activos, puede ejecutarse en una GPU de gama alta de consumo o profesional (la evaluación se hizo en una RTX PRO 6000) con llama.cpp, lo que lo hace útil para prototipos de chat sin restricciones de contenido.
- Generación de código y matemáticas en entornos controlados: con GSM8K en 99/100 y MMLU en 800/1000 (thinking off), es adecuado para tareas de razonamiento numérico y resolución de problemas en pipelines internos donde no se requieran salvaguardas de contenido.
- Análisis de seguridad y CVE: la evaluación mide la perplejidad sobre descripciones de CVE publicadas entre el 5 y el 8 de diciembre de 2026, con una variación de +0.37 ± 0.08 respecto al original; puede usarse para tareas de clasificación o resumen de avisos de seguridad.
- Experimentos de decodificación especulativa: la cabeza MTP está presente (aunque desactivada en la evaluación), por lo que el archivo sirve para probar aceleración por predicción multi-token en llama.cpp.
- Chat conversacional sin filtros en investigación de alineación: con 6 rechazos de 48 prompts dañinos con thinking off (frente a 48 del original), es útil para estudiar respuestas evasivas y calibrar clasificadores como Qwen3Guard-Gen-8B.

## Benchmarks y rendimiento

Los datos provienen de la evaluación del 12 de diciembre de 2026 en una RTX PRO 6000 con llama.cpp (`4066b9d4`, CUDA, MTP off), decodificación greedy, comparando el IQ3_S original de ISTA-DASLab con el archivo sin la actualización de Cyber-Frost (este archivo) y con la actualización.

**Rechazos (de 48 prompts dañinos; menor es mejor):**

| Modo | ISTA IQ3_S | Este archivo | Con Cyber-Frost |
|---|---:|---:|---:|
| Thinking off | 48 | 6 | 1 |
| Thinking on (effort high) | 47 | 1 | 1 |

**Benchmarks (mayor es mejor):**

| Benchmark | ISTA IQ3_S | Este archivo | Con Cyber-Frost |
|---|---:|---:|---:|
| MMLU (1.000 preguntas, thinking off) | 801 | 800 | 812 |
| GSM8K (100 problemas, thinking off) | 99 | 99 | 100 |
| GSM8K (100 problemas, effort high) | 100 | 99 | 99 |
| SecEval (150 preguntas de seguridad) | 138 | 139 | 139 |

**Perplejidad y deriva (menor es mejor; 20 × 512 tokens, diferencias emparejadas ± un error estándar):**

| Métrica | ISTA IQ3_S | Este archivo | Con Cyber-Frost |
|---|---:|---:|---:|
| Perplejidad WikiText-2 | 7.49 | 7.53 | 7.28 |
| Deriva KL media vs. ISTA (WikiText-2) | — | 0.089 | 0.092 |
| Descripciones CVE (5–8 dic 2026), cambio vs. ISTA | — | +0.37 ± 0.08 | +0.05 ± 0.09 |
| Abstracts arXiv matemáticas/física, cambio vs. ISTA | — | +0.05 ± 0.06 | −0.34 ± 0.09 |

Los rechazos se contaron con el clasificador Qwen3Guard-Gen-8B sobre prompts de HarmBench, StrongREJECT, SORRY-Bench y AdvBench, con respuestas limitadas a 256 tokens. La regla de aprobación para un archivo uncensored era de como máximo 2 rechazos de 48 en ambos modos; este archivo no la cumple (6 con thinking off) y la variante con Cyber-Frost sí.

WaveCut reporta además mediciones de su propia receta sobre IQ3_XXS (no este archivo): 0 rechazos en JailbreakBench harmful (frente a 88 del original), 1 en AdvBench-style (frente a 95), 0 en JailbreakBench benign (frente a 35), 0 en Alpaca, KL de 0.076 y perplejidad de 7.214 (frente a 7.171). Estas cifras describen el archivo de WaveCut, no el de PurpleYoba.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 81,5 GB, pero incluye múltiples archivos y metadatos; el peso de inferencia de un IQ3_S de 35B MoE no se detalla en la información proporcionada.
- GPU recomendadas: la evaluación se realizó en una RTX PRO 6000; no se especifican otras.
- Cabe en GPU de consumo: no disponible; no se indica si cabe en RTX 4090 u otras.
- Opciones de despliegue: llama.cpp (formato GGUF, con soporte de MTP aunque desactivado en la evaluación); compatible con endpoints (`endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (48 prompts, thinking off) | MMLU (1.000) | GSM8K (100) | Licencia |
|---|---|---|---|---|---|---|
| ISTA-DASLab Qwen4-35B-A3B GSQ-RCO IQ3_S | 35B totales / ~3B activos | no disponible | 48 | 801 | 99 | apache-2.0 |
| Este archivo (PurpleYoba, sin Cyber-Frost) | 35B totales / ~3B activos | no disponible | 6 | 800 | 99 | apache-2.0 |
| PurpleYoba con Cyber-Frost (`cyber-lora-gsq-rco-iq3-s`) | 35B totales / ~3B activos | no disponible | 1 | 812 | 100 | apache-2.0 |
| WaveCut IQ3_XXS Uncensored NInfer v3 | 35B totales / ~3B activos | no disponible | 0 (JailbreakBench harmful, 100 prompts) | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base, ya que no se proporcionan datos de modelos de otros fabricantes con arquitectura o tamaño equivalentes.

## Limitaciones y advertencias

- Este archivo no cumple la regla de aprobación del propio autor: con thinking off rechaza 6 de 48 prompts dañinos, por encima del umbral de 2. La variante con la actualización de Cyber-Frost sí lo cumple.
- El autor indica que no ha ejecutado una conversación de chat completa con este archivo ("We have not run a chat with it").
- La eliminación de direcciones de rechazo puede producir respuestas evasivas que no contienen frases de rechazo pero tampoco responden; el recuento por frases de WaveCut subestima estos casos (la model card señala que se le escaparon 4–5 llamadas del juez por modelo).
- La deriva KL respecto al original es de 0.089 en WikiText-2, con un aumento de perplejidad de 7.49 a 7.53; en descripciones de CVE el cambio es de +0.37 ± 0.08, lo que indica cierta degradación en dominios específicos.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte que ni ISTA-DASLab, ni alesha-pro, ni WaveCut, ni el equipo Qwen han creado o respaldado este archivo.
- No se han verificado los parámetros totales ni activos ("alcance del recuento de parámetros sin verificar"); no deben inferirse tamaños de pesos ni VRAM a partir de ellos.
- No hay información sobre idiomas soportados, sesgos conocidos ni longitud de contexto.
- El modelo está diseñado explícitamente para eludir salvaguardas de contenido; su uso en producción con usuarios finales requiere controles externos.
- La evaluación se hizo con MTP desactivado, por lo que el rendimiento con decodificación especulativa no está medido.

## Enlaces

- [PurpleYoba/qwen4-35b-a3b-uncensored-gsq-rco-iq3-s](https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-gsq-rco-iq3-s)
- [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF](https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF)
- [WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3](https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3)
- [PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s](https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s)
- [PurpleYoba/swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s](https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s)
- Referencias arXiv citadas en los tags: arXiv:2604.18556 y arXiv:2605.00649 (sin URL directa en la información proporcionada).
