# protoncracker/gemma-4-12b-it-littlebit-0.55bpw-channel

## Resumen

`gemma-4-12b-it-littlebit-0.55bpw-channel` es un artefacto de investigación publicado por el usuario protoncracker, que comprime el modelo `google/gemma-4-12B-it` mediante la técnica experimental LittleBit-2 (factorización binaria por bloques) hasta una densidad de 0,55 bits por peso. El resultado es un archivo empaquetado de 1,32–1,58 GB (frente a los 23,83 GB del original en bf16), pero con una calidad de modelo de lenguaje que el propio autor califica como inservible.

El interés del artefacto no es práctico sino metodológico: documenta de forma exhaustiva hasta dónde se puede comprimir un transformer de 12B antes de que la distribución de salida se degrade por completo. La model card reporta perplejidad en held-out de 3.324,7 frente a 283,4 del original (ratio 11,7), una concordancia top-1 del 30,6 % y una divergencia KL de 4,4092 nats por token. En los benchmarks de tarea (HellaSwag y Winogrande) el modelo se sitúa en el nivel del azar.

Su relevancia actual radica en la evidencia empírica que aporta sobre la sensibilidad de Gemma 4 12B-it al ruido de cuantización: incluso cuantizaciones estándar como Q8_0 o Q4_K_M alteran significativamente la distribución de salida, y una factorización binaria a ≤1 bit por peso la destruye. No debe desplegarse en producción bajo ninguna circunstancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: google/gemma-4-12B-it), pesos factorizados binariamente por bloques (LittleBit-2) |
| Parametros totales | 12B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base, no especificada en la model card) |
| Tipos de cuantizacion | LittleBit-2 a 0,55 bits por peso, con dos variantes de tabla de embeddings: Q4_0 y Q6_K; conversion a GGUF denso para evaluacion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetado (`model-q4_0.safetensors`, `model-q6_k.safetensors`) y GGUF denso derivado para llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` sin fine-tuning posterior. La compresión se realiza con LittleBit-2, un método experimental de factorización binaria por bloques que reduce cada matriz de pesos a una representación de aproximadamente 0,55 bits por peso. El autor advierte explícitamente que LittleBit-2 es en sí mismo un método experimental y que este trabajo lo lleva a su límite para documentar qué funciona y qué no.

No hay entrenamiento adicional ni ajuste por RLHF/DPO: la factorización se aplica directamente sobre los pesos liberados del modelo base. Para poder ejecutar el resultado en un motor estándar, el autor convierte el archivo empaquetado a un checkpoint denso (`code/lb_dense.py`) y de ahí a GGUF. Este paso es importante: el GGUF denso no está comprimido, cada peso vuelve a ser una matriz ordinaria, por lo que ocupa 23,83 GB exactamente igual que el original. No existe motor que ejecute el archivo empaquetado directamente.

La model card reporta también el error relativo del hidden state a lo largo de las 48 capas: 0,272 tras el bloque 0, mínimo de 0,174 tras el bloque 1, máximo de 0,543 tras el bloque 41 y 0,396 tras el bloque 47. El archivo `blocks.jsonl` del repositorio contiene el detalle por bloque.

## Capacidades

- Generación de texto: **no usable**. El autor indica explícitamente que el modelo comprimido no produce texto utilizable y que se publica para inspección, no para uso.
- Razonamiento, código y matemáticas: no evaluados de forma específica; los benchmarks de tarea disponibles (HellaSwag, Winogrande) sitúan el modelo en el nivel del azar.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Concordancia top-1 con el token más probable del original: 0,3062 (30,62 % de las posiciones).

## Casos de uso

- **Inspección de métodos de compresión extrema**: el artefacto sirve como referencia reproducible para investigadores que quieran comparar técnicas de factorización binaria por bloques frente a cuantizaciones estándar (Q8_0, Q4_K_M) sobre un mismo modelo base. Los ficheros `blocks.jsonl` y `code/lb_dense.py` permiten reproducir las mediciones de error relativo por bloque.
- **Estudio de sensibilidad a ruido de cuantización**: la model card documenta cómo Gemma 4 12B-it responde a distintas cuantizaciones de llama.cpp (Q8_0: perplejidad 292,66, KL 0,188, top-1 0,876; Q4_K_M: perplejidad 305,94, KL 1,092, top-1 0,647). Este caso de uso es análisis metodológico, no despliegue.
- **Validación de pipelines de conversión a GGUF**: el flujo empaquetado → denso → GGUF permite probar herramientas de conversión y motores de inferencia con un modelo de tamaño realista (23,83 GB densos) pero sin necesidad de disponer del original.
- **Benchmarking de motores de inferencia**: se han medido velocidades en llama.cpp build 44d5087 (2026-11-22) sobre A100 80 GB: 5.865,53 tok/s de prompt processing y 55,74 tok/s de generación con la variante Q4_0; 4.617,58 y 55,51 tok/s con Q6_K. Sirve para comparar rendimiento de motores, no calidad.
- **Docencia y divulgación sobre límites de la cuantización**: el caso ilustra con números concretos por qué la perplejidad aislada es una señal pobre de calidad y por qué conviene leerla junto a KL y concordancia top-1.
- **Reproducción de resultados negativos**: el modelo permite verificar que una factorización a ≤1 bit por peso sobre un transformer de 12B colapsa la distribución de salida, lo cual es útil como cita en artículos sobre compresión.

Ninguno de estos casos implica usar el modelo como generador de texto en producción.

## Benchmarks y rendimiento

Mediciones en held-out (32 filas × 1.024 tokens) reportadas en la model card:

| Medida held-out | Comprimido | Original |
|---|---|---|
| Next-token loss | 8,1091 | 5,6469 |
| Perplejidad | 3.324,7 | 283,4 |
| Concordancia top-1 con el token top del original | 0,3062 | 1 |
| KL(original → comprimido), nats por token | 4,4092 | 0 |

Resultados en motor (llama.cpp 44d5087 2026-11-22, A100 80 GB, GGUF denso):

| Fichero enviado | Dispositivo | GGUF denso | Fichero empaquetado | Perplejidad (original) | Top-1 | KL (nats/token) | Prompt tok/s (pp512) | Generación tok/s (tg128) |
|---|---|---|---|---|---|---|---|---|
| q4_0 | A100 80 GB | 23,83 GB | 1,32 GB | 3.279,4 (281,28) | 0,3006 | 4,4324 | 5.865,53 | 55,74 |
| q6_k | A100 80 GB | 23,83 GB | 1,58 GB | 3.338,9 (281,28) | 0,3043 | 4,4314 | 4.617,58 | 55,51 |

Contexto de cuantización del original sin modificar (llama.cpp 44d5087 2026-11-22, perplejidad del original sin cuantizar: 281,28):

| Cuantización del original | Perplejidad | KL al original sin cuantizar (nats/token) | Concordancia top-1 |
|---|---|---|---|
| Q8_0 | 292,66 | 0,188 | 0,876 |
| Q4_K_M | 305,94 | 1,092 | 0,647 |

Benchmarks de tarea (scorers de llama.cpp, build 44d5087 2026-11-22, sobre GGUF denso):

| Modelo | HellaSwag acc_norm | Winogrande | Tareas (HellaSwag / Winogrande) |
|---|---|---|---|
| Este modelo, fichero Q6_K (GGUF denso) | 25,0 % (IC 95 %: 21,0–29,5) | 51,0 % (± 2,2) | 400 / 500 |
| Original (GGUF bf16) | 51,2 % (IC 95 %: 46,4–56,1) | 57,0 % (± 2,2) | 400 / 500 |
| Original, Q8_0 | 53,2 % (IC 95 %: 48,4–58,1) | 54,6 % (± 2,2) | 400 / 500 |
| Original, Q4_K_M | 50,0 % (IC 95 %: 45,1–54,9) | 56,6 % (± 2,2) | 400 / 500 |
| Azar | 25 % | 50 % | |

Velocidad frente al original en el mismo motor: el GGUF denso Q4_0 corre a 5.865,53 tok/s de prompt y 55,74 tok/s de generación, frente a 5.868,30 y 55,72 tok/s del GGUF bf16 original (23,83 GB). La diferencia está dentro de la dispersión medida: la ruta densa no está comprimida, cada peso vuelve a ser una matriz bf16 ordinaria, por lo que el modelo es exactamente igual de grande y de rápido que el original y no puede ser más rápido. Lo mismo aplica a la variante Q6_K (4.617,58 / 55,51 tok/s).

## Requisitos de hardware

- VRAM para el fichero empaquetado: 1,32 GB (Q4_0) o 1,58 GB (Q6_K) en disco; no existe motor que ejecute el archivo empaquetado directamente.
- VRAM para la ruta ejecutable (GGUF denso): 23,83 GB, idéntica al modelo original en bf16. No hay ahorro de memoria en inferencia.
- GPU recomendadas para la ruta densa: A100 80 GB es la plataforma donde se han publicado mediciones. Cualquier GPU con ≥24 GB de VRAM podría alojar el GGUF denso en bf16, pero no hay mediciones publicadas en otras GPU.
- Cabe en GPU de consumo: el fichero empaquetado sí (1,32–1,58 GB), pero es inejecutable; el GGUF denso (23,83 GB) no cabe en GPU de consumo típicas de 8–16 GB.
- Opciones de despliegue: llama.cpp (build 44d5087 2026-11-22) es el único motor con mediciones publicadas, y solo sobre el GGUF denso. No se ha probado vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput medidos en A100 80 GB: 5.865,53 tok/s de prompt processing y 55,74 tok/s de generación (Q4_0 denso); 4.617,58 y 55,51 tok/s (Q6_K denso). Equivalentes al original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LittleBit-2, 0,55 bpw) | 12B | no disponible | Perplejidad 3.324,7; ratio 11,7 frente al original | apache-2.0 | Hugging Face (0 descargas) |
| google/gemma-4-12B-it (original bf16) | 12B | no disponible | Perplejidad 283,4 | no disponible en la información proporcionada | Modelo base referenciado |
| google/gemma-4-12B-it Q8_0 (llama.cpp) | 12B | no disponible | Perplejidad 292,66; KL 0,188; top-1 0,876 | no disponible en la información proporcionada | Cuantización estándar |
| google/gemma-4-12B-it Q4_K_M (llama.cpp) | 12B | no disponible | Perplejidad 305,94; KL 1,092; top-1 0,647 | no disponible en la información proporcionada | Cuantización estándar |
| gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel | 12B | no disponible | Perplejidad 1.911,4 frente a 86,5 del original (ratio ~22) | no disponible en la información proporcionada | Otro artefacto de la misma serie, también inservible como LM |

El autor indica que el modelo de la serie con menor perplejidad en held-out es `gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel`, que tampoco es utilizable como modelo de lenguaje. No se han encontrado en la información proporcionada otros modelos comparables de compresión binaria a 0,55 bits por peso.

## Limitaciones y advertencias

- **No es un modelo de lenguaje utilizable.** La model card lo declara explícitamente: el texto generado no es aprovechable. Publicado para inspección, no para uso.
- **Perplejidad 11,7 veces la del original** (3.324,7 frente a 283,4 en held-out). El propio autor fija el umbral de "no usable" en un ratio superior a 5.
- **Concordancia top-1 del 30,62 %** con el token más probable del original; KL de 4,4092 nats por token.
- **Nivel de azar en benchmarks de tarea**: HellaSwag 25,0 % (azar 25 %) y Winogrande 51,0 % (azar 50 %).
- **Sin ahorro real de memoria ni de velocidad**: el fichero empaquetado (1,32–1,58 GB) no es ejecutable por ningún motor; la ruta densa ocupa 23,83 GB y corre a la misma velocidad que el original.
- **Sensibilidad del modelo base a la cuantización**: Gemma 4 12B-it ya se degrada con cuantizaciones estándar (Q4_K_M reduce la concordancia top-1 al 64,7 % y eleva el KL a 1,092 nats/token). La perplejidad puede caer bajo ruido de cuantización en este texto, por lo que leerla aislada es una señal pobre de calidad.
- **Licencia apache-2.0**: el artefacto declara apache-2.0, pero la licencia del modelo base `google/gemma-4-12B-it` no se especifica en la información proporcionada; conviene verificar la compatibilidad antes de cualquier uso derivado.
- **Idiomas no especificados**: no hay información sobre cobertura lingüística.
- **Longitud de contexto no especificada**: heredada del modelo base pero no documentada en la model card.
- **Cero tracción**: 0 descargas y 0 likes en Hugging Face en el momento de la consulta; sin pipeline declarado.
- **Naturaleza experimental**: LittleBit-2 es un método experimental y el autor advierte que este trabajo lo lleva a su límite para mostrar qué funciona y qué no.

## Enlaces

- Hugging Face: https://huggingface.co/protoncracker/gemma-4-12b-it-littlebit-0.55bpw-channel
- Modelo base: google/gemma-4-12B-it (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Artefacto relacionado de la misma serie: gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel (referenciado en la model card; no se proporciona URL directa)
- Ficheros internos citados en la model card: `code/lb_dense.py`, `blocks.jsonl`, `model-q4_0.safetensors`, `model-q6_k.safetensors` (en el repositorio de Hugging Face)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
