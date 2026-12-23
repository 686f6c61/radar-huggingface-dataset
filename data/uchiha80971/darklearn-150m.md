# Uchiha80971/darklearn-150m

## Resumen

darklearn-150m es un transformer a nivel de caracter de 170,4 millones de parámetros (d_model 768, 24 capas, 12 cabezas de atención, bloque de 256 tokens, vocabulario de 97 caracteres) desarrollado por Gaurav Singh Bisht (usuario Uchiha80971 en Hugging Face) y entrenado desde cero. Su principal particularidad no es el modelo en sí, sino el método de entrenamiento: layer-to-layer, que mantiene en la GPU únicamente la capa que se está computando en cada momento, almacenando los pesos en disco en bf16 y los estados de Adam en CPU. Esto permite entrenar con un pico de memoria GPU de solo 2,294 GB, es decir, en una T4 gratuita de Kaggle.

El modelo se entrenó únicamente 877 de los 3.000 pasos previstos (sesión de 5 horas con guarda de tiempo), por lo que se trata de un checkpoint temprano publicado como prueba de concepto de que el método produce un modelo que genera texto legible. El entrenamiento usó 128 millones de caracteres: 64 millones de TinyStories y 64 millones de Simple Wikipedia, a partes iguales.

Es relevante ahora porque demuestra de forma reproducible y con métricas honestas que es posible entrenar transformers de escala media en hardware de consumo extremadamente limitado, con gradientes exactos (perplejidad idéntica a entrenamiento normal en la prueba controlada: 11,75 frente a 11,75). Incluye además un artefacto comprimido propio ("smallbite") de 56,1 MB a 2,63 bits por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de caracter (d_model 768, 24 capas, 12 cabezas, bloque 256) |
| Parametros totales | 170,4 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 caracteres (tamaño de bloque) |
| Tipos de cuantizacion | bf16 (pesos originales); artefacto "smallbite" (SVD de bajo rango + residual agrupado de 1 bit) a 2,6328 bits/peso |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Ficheros binarios bf16 por capa (`block_0.bin` ... `block_23.bin`, `tok_emb.bin`, `pos_emb.bin`, `ln_f.bin`, `lm_head.bin`) + `manifest.json`; artefacto comprimido `model.smallbite` + `sidecar.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar a nivel de carácter, con embeddings de token y de posición, 24 bloques de atención y MLP, normalización final y cabeza de lenguaje, con un vocabulario de 97 caracteres. La innovación está en el procedimiento de entrenamiento layer-to-layer: cada bloque de pesos reside en disco en bf16; en la pasada forward se carga un bloque cada vez, se guarda su activación de entrada y se libera de la GPU; en la backward se recargan los bloques en orden inverso y se recalcula el forward a partir de la activación guardada, obteniendo gradientes exactos (backpropagation real, no aproximada). Las actualizaciones del optimizador se escriben de vuelta a disco en bf16 con redondeo estocástico para no perder actualizaciones pequeñas, y los estados de Adam se mantienen en bf16 en CPU.

El entrenamiento usó 128 millones de caracteres (50/50 entre TinyStories y Simple Wikipedia en su versión "simple"), con un pico de memoria GPU de 2,294 GB y un tiempo de paso de ~20,5 s (57 % backward, 27 % forward, 15 % optimizador). Se completaron 877 de los 3.000 pasos planificados; la pérdida de entrenamiento bajó de 4,6405 a 1,0363 (media de las últimas 20: 1,0568) y la perplejidad de validación medida fue de 3,07. No hubo RLHF, DPO ni ajuste por instrucciones. El paper del autor menciona una comparación controlada de paridad con un modelo de 472,8 M: 4,29 veces menos memoria y 8,53 veces más lento.

## Capacidades

- Generación de texto a nivel de carácter en inglés, con estilo de cuento infantil (TinyStories) y frases simples de Wikipedia.
- Continuación de prompts cortos: produce inglés legible en prompts narrativos ("Once upon a time", "The little dog").
- Capacidad de generación con muestreo (temperatura 0,8) y decodificación greedy.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingüe: no; solo inglés.
- No dispone de modo de razonamiento (etiquetas think), visión, audio ni capacidades multimodales.
- No está ajustado por instrucciones ni es un chatbot; no tiene ajuste de seguridad.

## Casos de uso

- Prueba de concepto de entrenamiento con memoria GPU mínima: sirve para validar que el método layer-to-layer entrena un transformer real en una T4 gratuita de Kaggle, con gradientes exactos verificados (perplejidad 11,75 frente a 11,75 en la prueba controlada).
- Investigación educativa sobre backpropagation con recálculo: el modelo y su código (`talk_smallbite.py`, ficheros por capa) permiten estudiar cómo se guardan activaciones y se recargan bloques en orden inverso durante el backward.
- Generación de cuentos infantiles sintéticos a pequeña escala: con prompts narrativos como "Once upon a time" produce historias cortas con personajes y trama simple, útil para generar datos de estilo TinyStories.
- Evaluación de compresión extrema de pesos: el artefacto `model.smallbite` (56,1 MB, 2,6328 bits/peso, 6,08 veces más pequeño que los 340,94 MB en bf16) permite estudiar el impacto de SVD de bajo rango más residual de 1 bit en la perplejidad (3,07 → 4,54 → 3,30 tras fine-tune de escalas).
- Benchmark de referencia para métodos de entrenamiento con memoria reducida: la comparación de paridad con 472,8 M (4,29× menos memoria, 8,53× más lento) sirve como línea base reproducible.
- Prototipado de inferencia en hardware muy limitado: el pico de memoria de evaluación es de 0,795 GB, por lo que puede ejecutarse en GPUs de gama baja o en CPU para experimentos de decodificación a nivel de carácter.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pasos entrenados | 877 / 3.000 planificados |
| Train loss | 4,6405 → 1,0363 (tail-20: 1,0568) |
| Perplejidad de validacion | 3,07 |
| Pico de memoria GPU en entrenamiento | 2,294 GB (Kaggle T4) |
| Pico de memoria GPU en evaluacion | 0,795 GB |
| Tiempo por paso | ~20,5 s (backward 57 %, forward 27 %, optimizador 15 %) |
| Perplejidad tras compresion smallbite | 3,07 → 4,54 comprimido → 3,30 tras fine-tune de escalas |
| Prueba de exactitud (paridad) | Perplejidad 11,75 frente a 11,75 con entrenamiento normal |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,795 GB de pico en evaluación (medido en una T4 de Kaggle).
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el entrenamiento se realizó en una T4 gratuita de Kaggle.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y probablemente en CPU, dado el pico de 0,795 GB.
- Opciones de despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI; el repositorio incluye `talk_smallbite.py` como runner para el artefacto comprimido.
- Latencia y throughput: no disponibles; el tiempo de paso de entrenamiento es de ~20,5 s por paso en T4, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darklearn-150m | 170,4 M | 256 caracteres | Char-level, entrenamiento layer-to-layer | CC BY-SA 4.0 | Hugging Face y GitHub |
| TinyStories (modelos de referencia de Eldan y Li) | ~1 M a 33 M | Variable | Token-level, cuentos infantiles | No disponible en la información | No disponible en la información |
| Microsoft L2L (2020) | No disponible | No disponible | Layer-to-layer como trabajo previo citado | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint temprano: solo 877 de 3.000 pasos planificados; el autor lo describe explícitamente como prueba de concepto de que el método entrena un modelo que habla.
- Aprendió estilo narrativo, no hechos: los prompts de conocimiento ("The Earth is", "Water is made of") entran en bucles repetitivos ("the state of the state of...").
- No está ajustado por instrucciones, no es un chatbot y no tiene ajuste de seguridad.
- Modelo a nivel de carácter con contexto de solo 256 caracteres, lo que limita la coherencia a frases cortas.
- Solo inglés; no hay capacidades multilingües.
- Riesgo alto de alucinación y repetición en dominios fuera de cuentos infantiles.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obligación de compartir derivados bajo la misma licencia; conviene revisar los términos antes de integrarlo en productos propietarios.
- El artefacto comprimido smallbite degrada la perplejidad de 3,07 a 3,30 tras fine-tune de escalas; no es equivalente al modelo original.
- Entrenado únicamente en hardware gratuito (Kaggle T4); no hay garantías de calidad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Uchiha80971/darklearn-150m
- Repositorio GitHub: https://github.com/UchihaTheGOD/darklearn
- Paper (Markdown): https://github.com/UchihaTheGOD/darklearn/blob/main/PAPER.md
- Paper (PDF): https://github.com/UchihaTheGOD/darklearn/blob/main/PAPER.pdf
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Simple Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
