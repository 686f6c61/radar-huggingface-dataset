# patrickbdevaney/GLM-5.3-Flash-REAP50-FP8-v2

## Resumen

GLM-5.3-Flash-REAP50-FP8-v2 es un checkpoint derivado del modelo multimodal `zai-org/GLM-5.3-Flash` (321,3B parámetros en FP8) al que se le ha aplicado una poda del 50 % de los expertos enrutados en cada capa MoE mediante la técnica REAP (pass-2). Lo publica el usuario `patrickbdevaney` y conserva el formato FP8 E4M3 original del modelo base, lo que lo convierte en la versión de mayor fidelidad de la familia podada y en el checkpoint maestro desde el que se construyen las variantes NVFP4 y GGUF.

El modelo conserva la arquitectura `Glm5NextForConditionalGeneration` (`glm5_next`) de 45 capas de decodificación —34 capas de atención lineal KDA y 11 capas MLA con atención dispersa DSA— más una torre de visión de 24 bloques. Tras la poda quedan 165,5B parámetros por recuento de safetensors y 144 de los 288 expertos enrutados por capa MoE, manteniendo el enrutado top-8 y el experto compartido. La longitud de contexto se mantiene en 1.048.576 tokens.

Su relevancia radica en que reduce el peso en disco a 160,6 GiB (frente a los 305,8 GiB del original) manteniendo una concordancia top-1 de 0,8425 con el modelo sin podar sobre 241.516 tokens de validación evaluados en modo teacher-forced. La licencia MIT heredada del modelo base facilita su uso comercial, aunque el tamaño sigue exigiendo hardware de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Glm5NextForConditionalGeneration` (`glm5_next`), transformer híbrido: 45 capas de decodificación (34 KDA de atención lineal + 11 MLA con atención dispersa DSA), torre de visión de 24 bloques, hidden size 4096 |
| Parametros totales | 165.470.880.558 (165,5B) por recuento de safetensors |
| Parametros activos | no disponible (no computados por el autor) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`, sin cambios) |
| Tipos de cuantizacion | FP8 E4M3 con escalas de bloque 128×128 (F32 `weight_scale_inv`) en expertos enrutados y compartidos, proyecciones MLA y capas densas 0–2; BF16 en atención KDA, indexador DSA, routers, embeddings, `lm_head`, torre de visión y pesos de hiperconexión. Existen variantes NVFP4 y GGUF publicadas aparte |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (62 shards, 172.416.620.840 bytes / 160,6 GiB en disco) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con dos mecanismos de atención distintos: 34 capas KDA (atención lineal) y 11 capas MLA con atención dispersa DSA. Las capas 0–2 usan MLP denso y las capas 3–44 son MoE. Cada capa MoE conserva 144 de los 288 expertos enrutados tras la poda, con enrutado top-8 y un experto compartido sin cambios. Se mantiene el bloque MTP (multi-token prediction) como capa 45, podado también a 144 expertos (`num_nextn_predict_layers: 1`), y el modelo incluye una torre de visión de 24 bloques que lo habilita para tareas image-text-to-text.

La poda se realizó con REAP en una segunda pasada (pass-2), seleccionando cada experto de forma individual, y se aplicó un "healing" con escalares por capa medidos. La calibración empleó secuencias de 2.048 tokens. El autor indica que la selección v3 (en la carpeta `pass3-hope/`) usa el método HOPE con un suelo de dominio (`protect_frac = 0.04`), pero no ha sido evaluada y su healing recurrió a un estimador de respaldo (primer momento) que en datos de v2 dio 0,7149 frente a 0,9111 medido con router replay, una sobrecorrección de aproximadamente el 30 %. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en un contexto de hasta 1.048.576 tokens.
- Procesamiento multimodal image-text-to-text gracias a la torre de visión de 24 bloques (pipeline `image-text-to-text`).
- Generación de código: la evaluación del build NVFP4 de esta máscara v2 conservó el 94,8 % de la puntuación HumanEval+ del modelo sin podar.
- Razonamiento multi-paso y uso como modelo conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`) y con la librería `transformers`.
- Predicción multi-token (bloque MTP) presente como capa 45, lo que habilita decodificación especulativa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo conserva el 94,8 % de HumanEval+ en el build NVFP4, por lo que es adecuado para autocompletado y generación de funciones en pipelines de CI/CD, siempre que se disponga de memoria suficiente para el checkpoint FP8 o se use la variante NVFP4 en dispositivos de 128 GB.
- Análisis de documentos largos: con 1.048.576 tokens de contexto puede procesar repositorios completos, expedientes o libros técnicos en una sola pasada sin troceado, lo que simplifica tareas de resumen y extracción de información.
- Asistente multimodal: la torre de visión permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas en flujos de atención al cliente o soporte técnico.
- Evaluación comparativa de técnicas de poda: al ser el checkpoint maestro con concordancia top-1 medida (0,8425) frente al modelo sin podar, sirve como referencia para investigar el impacto de REAP, HOPE y distintas cuantizaciones.
- Razonamiento multi-paso con decodificación especulativa: el bloque MTP permite acelerar la inferencia en servidores con vLLM o TGI, útil en tareas de agentes y planificación.
- Despliegue en clústeres de gama alta: en nodos H100/H200/B200 con 160,6 GiB de pesos FP8, el modelo puede servir cargas de trabajo de investigación que requieran la máxima fidelidad de la versión podada.
- Generación de datos sintéticos y destilación: como checkpoint de alta fidelidad, puede usarse para generar respuestas de referencia en la construcción de datasets para modelos más pequeños.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Concordancia top-1 vs modelo sin podar | 0,8425 | 241.516 tokens de validación, teacher-forced, v2 FP8 |
| Concordancia top-1 vs modelo sin podar | 0,8386 | v2 NVFP4 |
| Retencion HumanEval+ | 94,8 % | Build NVFP4 de la máscara v2, generación emparejada |
| Concordancia top-1 vs modelo sin podar | 0,8370 | v1 FP8 (superada) |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible. El autor advierte que el build NVFP4 alcanzó el límite de tokens en el 44–72 % de los prompts de conocimiento general e instrucciones, por lo que el rendimiento generativo fuera de código no está validado.

## Requisitos de hardware

- VRAM estimada para inferencia: 160,6 GiB en FP8 (172.416.620.840 bytes); no cabe en dispositivos de 128 GB. La variante NVFP4 ocupa 98,2 GiB y sí cabe en 128 GB.
- GPU recomendadas: H100, H200 o B200 para el checkpoint FP8; el autor publica recetas (no probadas) para DGX Spark, RTX 50/40/30-series, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU en el repositorio `PORTING/`.
- GPU de consumo: el FP8 no cabe en ninguna GPU de consumo actual; la variante NVFP4 de 98,2 GiB tampoco cabe en una RTX 4090 (24 GB) y requiere múltiples GPU o el build GGUF para llama.cpp.
- Opciones de despliegue: `transformers`, vLLM, TGI, llama.cpp y Ollama mediante los builds GGUF publicados en `GLM-5.3-Flash-REAP50-GGUF`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Concordancia top-1 vs base | Licencia | Tamano en disco |
|---|---|---|---|---|---|
| GLM-5.3-Flash-REAP50-FP8-v2 (este) | 165,5B | 1.048.576 | 0,8425 | MIT | 160,6 GiB |
| GLM-5.3-Flash-REAP50-NVFP4-v2 | no disponible | 1.048.576 | 0,8386 | MIT | 98,2 GiB |
| GLM-5.3-Flash-REAP50-FP8 (v1) | no disponible | 1.048.576 | 0,8370 | MIT | 157,0 GiB |
| zai-org/GLM-5.3-Flash (base) | 321,3B | 1.048.576 | referencia | MIT | 305,8 GiB |

No se dispone de datos de benchmarks estándar para comparar con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- La poda del 50 % de expertos introduce degradación: la concordancia top-1 frente al modelo sin podar es de 0,8425, lo que implica que aproximadamente un 16 % de las predicciones difieren del original en modo teacher-forced.
- El build NVFP4 de esta máscara alcanzó el límite de tokens en el 44–72 % de los prompts de conocimiento general e instrucciones, lo que sugiere un riesgo elevado de respuestas truncadas o degeneradas fuera de tareas de código.
- La versión v3 en `pass3-hope/` no ha sido evaluada y su healing usó un estimador de respaldo con una sobrecorrección estimada del 30 %; no debe usarse en producción.
- El checkpoint FP8 de 160,6 GiB no cabe en dispositivos de 128 GB; para esos entornos hay que usar la variante NVFP4, con las limitaciones generativas citadas.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo podado.
- La licencia MIT permite uso comercial, pero el modelo base no documenta en esta ficha restricciones adicionales; conviene revisar la licencia del repositorio `zai-org/GLM-5.3-Flash`.
- La calibración de la poda usó secuencias de 2.048 tokens, muy por debajo del contexto máximo de 1.048.576; el comportamiento en contextos muy largos tras la poda no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8-v2
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante NVFP4 v2: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4-v2
- Variante GGUF: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-GGUF
- Variante v1 FP8 (superada): https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8
- Variante v1 NVFP4 (superada): https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4
- Repositorio con recetas de portabilidad: https://github.com/patrickbdevaney/glm-5.3-reap/tree/main/PORTING
- Paper referenciado en los tags: arxiv:2510.13999
