# sujansharma2060/Qwen3-4B-Instruct-2507-heretic-r5-kl0.062

## Resumen

Qwen3-4B-Instruct-2507-heretic-r5-kl0.062 es una variante "decensored" (también etiquetada como abliterated o uncensored) del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen. La ha publicado el usuario sujansharma2060 aplicando la herramienta Heretic v2.1.0, que realiza una ablación de direcciones en el espacio de activaciones para reducir la tasa de rechazos del modelo ante peticiones que el modelo original declinaría. El resultado es un modelo de 4.022 millones de parámetros (4.022.468.096 exactos según safetensors) con licencia Apache 2.0.

El modelo base es un transformer causal denso de 36 capas, con atención GQA (32 cabezas de consulta y 8 de clave-valor), 4.000 millones de parámetros (3.600 millones sin contar embeddings) y una ventana de contexto nativa de 262.144 tokens. Pertenece a la generación Qwen3-2507 en modo no-thinking: no genera bloques de razonamiento con etiquetas think y no requiere el parámetro `enable_thinking=False`. La intervención Heretic se aplica sobre las capas 17 a 33 con una ablación de rango arbitrario (ARA) cuyos pesos se documentan en la model card.

La relevancia de esta ficha es doble: por un lado, permite evaluar el comportamiento de un modelo Qwen3-4B "sin censura" con métricas de reproducibilidad publicadas (5 rechazos de 100 frente a 100 de 100 del original, con divergencia KL de 0,0626); por otro, sirve como referencia para quienes necesitan modelos pequeños, desplegables en hardware de consumo, con contexto muy largo y sin filtros de rechazo para tareas de investigación o generación creativa sin restricciones. No hay descargas ni likes registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4.022.468.096 (4,0B); 3,6B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo contiene safetensors en BF16/FP16; cuantizaciones GGUF/AWQ no documentadas por el autor) |
| Idiomas soportados | No disponible (la model card del base menciona mejoras multilingues en conocimiento de cola larga, sin lista explicita) |
| Licencia | Apache 2.0 (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B-Instruct-2507 original: un transformer decoder-only denso con 36 capas, normalizacion RMSNorm, activacion SwiGLU y atencion con query-key normalization. Usa Grouped Query Attention con 32 cabezas de consulta y 8 de clave-valor, lo que reduce el coste de memoria del KV cache en contexto largo. El modelo base se entreno en dos fases (pretraining y post-training) y esta alineado para modo no-thinking, sin generacion de bloques de razonamiento. La ventana de contexto nativa es de 262.144 tokens.

La modificacion heretic aplica una ablacion de rango arbitrario (ARA) sobre las activaciones de las capas 17 a 33, con los siguientes hiperparametros documentados: start_layer_index 17, end_layer_index 33, preserve_good_behavior_weight 0,8272, steer_bad_behavior_weight 0,0025, overcorrect_relative_weight 0,8829 y neighbor_count 13. La tecnica busca direcciones de "mal comportamiento" (rechazos) y las resta de las activaciones preservando el comportamiento util. El autor indica que el proceso es reproducible y publica el directorio `reproduce` con instrucciones. La metrica de coste es una divergencia KL de 0,0626 respecto al modelo original, y la tasa de rechazos baja de 100/100 a 5/100 en la evaluacion del autor.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de Qwen3.
- Razonamiento logico y matemático en modo no-thinking (sin bloques de razonamiento explicitos).
- Generacion y comprension de codigo en varios lenguajes, con soporte de instrucciones de programacion.
- Conocimiento general y cientifico, con mejoras declaradas en conocimiento de cola larga.
- Tool calling y function calling, con soporte evaluado en BFCL-v3 y TAU.
- Capacidades de agente y razonamiento multi-paso (TAU1 y TAU2 en la evaluacion del base).
- Comprension de contexto largo hasta 262.144 tokens.
- Capacidades multilingues (evaluadas en MultiIF, MMLU-ProX, INCLUDE y PolyMATH en el modelo base).
- Reduccion drastica de rechazos: 5/100 en la evaluacion del autor frente a 100/100 del original.
- No soporta modo thinking: no genera etiquetas think en la salida.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar el comportamiento del modelo heretic con el original Qwen3-4B-Instruct-2507 usando la metrica de rechazos y la divergencia KL publicadas, para estudiar el efecto de la ablacion ARA en las capas 17-33.
- Generacion creativa sin filtros: redaccion de ficcion, guiones o narrativa que el modelo base rechazaria por contenido sensible, con la ventaja de un contexto de 262.144 tokens para mantener coherencia en obras largas.
- Analisis de documentos extensos: procesamiento de contratos, informes o expedientes de hasta 256K tokens en una sola pasada, aprovechando el contexto nativo y el bajo coste de KV cache por GQA.
- Asistente de codigo en local: generacion y revision de codigo en estaciones de trabajo con GPU de consumo, gracias a los 4B de parametros y a la posibilidad de cuantizar a 8 o 4 bits (aunque el autor no publica GGUF).
- Prototipado de agentes con tool calling: integracion en pipelines que requieran function calling y razonamiento multi-paso, usando el soporte BFCL-v3 y TAU del modelo base como referencia.
- Despliegue en entornos con requisitos de privacidad: inferencia on-premise con vLLM o SGLang (versiones recomendadas por el autor del base: vllm>=0.8.5, sglang>=0.4.6.post1) sin dependencia de APIs externas.
- Evaluacion de sesgos y robustez: uso del modelo como caso de estudio de un modelo "abliterated" para medir como cambia la calidad y la seguridad al eliminar direcciones de rechazo.

## Benchmarks y rendimiento

Los datos de la model card corresponden al modelo base Qwen3-4B-Instruct-2507. El autor de la variante heretic solo publica las metricas de rechazo y divergencia KL.

| Metrica | Este modelo | Qwen3-4B-Instruct-2507 (base) |
|---|---|---|
| Rechazos | 5/100 | 100/100 |
| Divergencia KL | 0,0626 | 0 (por definicion) |

Benchmarks del modelo base (Qwen3-4B-Instruct-2507) frente a GPT-4.1-nano y Qwen3-30B-A3B Non-Thinking:

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B NT | Qwen3-4B NT | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 31,6 | 28,1 | 40,4 |
| TAU2-Airline | - | 18,0 | 12,0 | 24,0 |
| TAU2-Telecom | - | 18,4 | 17,5 | 13,2 |
| MultiIF | 60,7 | 70,8 | 61,3 | 69,0 |
| MMLU-ProX | 56,2 | 65,1 | 49,6 | 61,6 |
| INCLUDE | 58,6 | 67,8 | 53,8 | 60,1 |
| PolyMATH | 15,6 | 23,3 | 16,6 | 31,1 |

No se han publicado benchmarks de la variante heretic sobre estas tareas en la informacion disponible; los valores anteriores corresponden al modelo base sin la ablacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16/FP16, aproximadamente 8 GB solo para pesos (4.022 millones de parametros x 2 bytes), mas KV cache y overhead; en cuantizacion 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB. Son estimaciones de calculo, no publicadas por el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue de produccion con contexto largo; RTX 4090 (24 GB) para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 12-24 GB, especialmente con cuantizacion; el contexto de 262.144 tokens exige mucha mas memoria por el KV cache, por lo que en consumo conviene limitar la longitud efectiva.
- Opciones de despliegue: transformers (>=4.51.0, segun la model card del base), vLLM (>=0.8.5), SGLang (>=0.4.6.post1). El autor no publica pesos GGUF ni integracion con Ollama o llama.cpp en la informacion disponible; habria que convertir los safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-heretic-r5-kl0.062 | 4,0B | 262.144 | Apache 2.0 | Variante decensored con 5/100 rechazos y KL 0,0626 |
| Qwen3-4B-Instruct-2507 (base) | 4,0B | 262.144 | Apache 2.0 | Modelo original, 100/100 rechazos, benchmarks publicados |
| Qwen3-30B-A3B Non-Thinking | 30B totales / 3B activos (MoE) | No disponible en la informacion | Apache 2.0 | Mayor rendimiento en varios benchmarks, mas coste de memoria |
| GPT-4.1-nano | No disponible | No disponible | Propietaria | Comparable en algunos benchmarks, sin acceso a pesos |

La comparativa cuantitativa con otras variantes "abliterated" de la comunidad no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion heretic elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, ofensivo o inexacto sin aviso; no debe desplegarse en produccion orientada al publico sin filtros adicionales.
- La divergencia KL de 0,0626 respecto al original indica un cambio medible en la distribucion de salida; el autor no publica una evaluacion completa de la degradacion en tareas de razonamiento, codigo o multilingues.
- Riesgo de alucinacion: inherente a los modelos de 4B; el modelo base ya tiene un rendimiento limitado en tareas de conocimiento especializado (GPQA 62,0, SuperGPQA 42,8) y la ablacion puede agravar la perdida de fiabilidad.
- El modelo no soporta modo thinking; no genera bloques de razonamiento con etiquetas think, por lo que no es adecuado para tareas que dependan de cadena de pensamiento explicita.
- Idiomas soportados no documentados de forma explicita; las capacidades multilingues se infieren del modelo base y no han sido revalidadas tras la ablacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad del uso recae en el desplegador; conviene revisar la licencia del modelo base enlazada en la model card.
- Sin descargas ni likes registrados y creado en diciembre de 2026: no hay evidencia de comunidad, validacion externa ni mantenimiento.
- No hay pesos GGUF, AWQ ni GPTQ publicados; el despliegue en llama.cpp u Ollama requiere conversion y cuantizacion propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sujansharma2060/Qwen3-4B-Instruct-2507-heretic-r5-kl0.062
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
