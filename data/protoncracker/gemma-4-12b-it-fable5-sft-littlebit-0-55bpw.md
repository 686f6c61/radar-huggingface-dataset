# protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.55bpw

## Resumen

Este repositorio contiene un artefacto de investigación publicado por el usuario protoncracker: una versión del modelo Gemma 4 12B-it de Google sometida a un ajuste fino con LoRA (fusionado) sobre tres conjuntos de datos de trazas de "Fable-5" y, posteriormente, comprimida mediante la técnica experimental LittleBit-2 a 0,55 bits por peso con factorización en bloques. El resultado es un archivo empaquetado de 1,32-1,58 GB que ocupa una fracción del tamaño del modelo original (23,83 GB en bf16).

El propio autor advierte de forma explícita de que **el modelo no funciona como modelo de lenguaje**: la perplejidad en datos retenidos es de 12.089,4 frente a 86,5 del original (ratio 139,7), la coincidencia top-1 con el token original es del 20,3 % y la divergencia KL es de 5,66 nats por token. El repositorio se publica únicamente para que la medición pueda inspeccionarse, no para su uso.

Su relevancia es, por tanto, metodológica: documenta con detalle el efecto de la cuantización binaria extrema sobre un modelo sensible al ruido de cuantización, y muestra que la perplejidad por sí sola es una señal pobre de calidad en este régimen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-12B-it), con pesos factorizados en binario (LittleBit-2, block-wise) |
| Parametros totales | 12B (modelo base); el archivo empaquetado ocupa 1,32 GB (q4_0) y 1,58 GB (q6_k) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | LittleBit-2 a 0,55 bits por peso (binario, block-wise); archivos empaquetados q4_0 y q6_k; conversión a GGUF denso Q4_0/Q6_K |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-q4_0.safetensors, model-q6_k.safetensors); conversión a GGUF denso |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer de 12.000 millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA que posteriormente se fusionó, utilizando tres datasets de trazas: `PawanKrd/claude-fable-5-code`, `victor/fable-5-boeing-747-trace` y `armand0e/claude-fable-5-claude-code`. No se detallan hiperparámetros, número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales.

La innovación técnica es la compresión LittleBit-2 a 0,55 bits por peso mediante factorización en bloques. El autor indica que el error relativo del estado oculto en datos retenidos es de 0,209 tras el bloque 0 y 0,429 tras el bloque 47, con un mínimo de 0,068 tras el bloque 16 y un máximo de 0,564 tras el bloque 41. El archivo empaquetado no puede ejecutarse directamente en ningún motor: para evaluarlo se convirtió a un checkpoint denso (`code/lb_dense.py`) y luego a GGUF, lo que implica que el GGUF resultante tiene el mismo tamaño y velocidad que el original (23,83 GB), sin ganancia de compresión en ejecución.

## Capacidades

- El autor declara explícitamente que el modelo **no produce texto utilizable**.
- Coincidencia top-1 con el token original: 0,2030 (20,3 %), prácticamente a nivel de azar.
- En los benchmarks de tarea (HellaSwag y Winogrande) el modelo está a nivel de azar.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles.
- Capacidad de generación de código: no evaluada de forma independiente; el ajuste fino se hizo sobre trazas de código, pero el resultado comprimido no es funcional.

## Casos de uso

- **Inspección de la metodología LittleBit-2**: el repositorio sirve para reproducir y auditar las mediciones de perplejidad, KL y acuerdo top-1 publicadas en la model card, comparando el archivo empaquetado con el original.
- **Estudio del ruido de cuantización en Gemma 4 12B-it**: el autor documenta que el original ya se degrada con Q8_0 (perplejidad 84,80, KL 0,089, acuerdo 0,909) y Q4_K_M (perplejidad 81,22, KL 0,643, acuerdo 0,687), lo que convierte este artefacto en un caso de estudio sobre sensibilidad a cuantización.
- **Validación de pipelines de conversión**: el script `code/lb_dense.py` y la ruta packed → dense → GGUF → llama.cpp permiten probar herramientas de conversión de formatos en un caso extremo.
- **Referencia negativa en evaluación de modelos**: útil como ejemplo documentado de un ratio de perplejidad de 139,7 veces el original, frente a la regla del autor de que un ratio superior a 5 ya es "no utilizable".
- **Investigación sobre factorización binaria de pesos**: el archivo `blocks.jsonl` con el error relativo por bloque (48 bloques) permite analizar en qué capas se concentra la degradación.
- **Benchmarking de motores de inferencia**: las cifras de llama.cpp en A100 40 GB (6.225 tok/s de prompt, 48,13 tok/s de generación) y A100 80 GB (6.070 tok/s de prompt, 55,78 tok/s de generación) sirven como referencia de rendimiento del modelo base en esos motores.

## Benchmarks y rendimiento

Datos de calidad en datos retenidos (32 filas × 1024 tokens):

| Medida (held-out) | Comprimido | Original |
|---|---|---|
| Next-token loss | 9,4001 | 4,4607 |
| Perplejidad | 12.089,4 | 86,5 |
| Acuerdo top-1 con el token original | 0,2030 | 1 |
| KL (original → comprimido), nats/token | 5,6623 | 0 |

Resultados en llama.cpp con el GGUF denso del archivo empaquetado:

| Archivo | Dispositivo | GGUF denso | Empaquetado | Perplejidad (original) | Acuerdo top-1 | KL (nats/token) | Build llama.cpp | Prompt tok/s (pp512) | Generación tok/s (tg128) |
|---|---|---|---|---|---|---|---|---|---|
| q4_0 | A100 40 GB | 23,83 GB | 1,32 GB | 12.786,8 (86,27) | 0,1962 | 5,7315 | c212d25 2026-11-23 | 6.225,38 | 48,13 |
| q6_k | A100 80 GB | 23,83 GB | 1,58 GB | 12.176,3 (86,27) | 0,1997 | 5,6746 | f4f6f2e 2026-11-23 | 6.070,08 | 55,78 |

Cuantización del original en llama.cpp (referencia):

| Cuantización | Perplejidad | KL al original sin cuantizar (nats/token) | Acuerdo top-1 |
|---|---|---|---|
| Q8_0 | 84,80 | 0,089 | 0,909 |
| Q4_K_M | 81,22 | 0,643 | 0,687 |

Benchmarks de tarea (HellaSwag y Winogrande, con los scorers de llama.cpp): el autor indica que el modelo está a nivel de azar en ambos, pero la tabla de resultados está truncada en la información proporcionada.

Rendimiento comparado con el original en el mismo motor: en A100 40 GB el original bf16 (23,83 GB) alcanza 6.014,33 tok/s de prompt y 48,14 tok/s de generación; en A100 80 GB, 6.015,25 tok/s de prompt y 55,75 tok/s de generación. Las diferencias están dentro del margen de dos desviaciones estándar o del 1 %, porque la ruta densa no está comprimida. En CPU (44 núcleos), el original bf16 alcanza 78,90 tok/s de prompt y 3,23 tok/s de generación.

## Requisitos de hardware

- **VRAM para el archivo empaquetado**: 1,32 GB (q4_0) o 1,58 GB (q6_k) en disco, pero no existe motor que ejecute el formato empaquetado directamente.
- **VRAM para ejecución real**: el GGUF denso resultante ocupa 23,83 GB, idéntico al original en bf16.
- **GPU medidas**: A100 40 GB (q4_0) y A100 80 GB (q6_k).
- **GPU de consumo**: el autor no proporciona mediciones en GPUs de consumo; por tamaño (23,83 GB) no cabe en GPUs de 24 GB o menos sin cuantización adicional del GGUF denso.
- **Opciones de despliegue**: llama.cpp (builds c212d25, f4f6f2e y 44d5087 de noviembre de 2026). No se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput**: prompt 6.225,38 tok/s y generación 48,13 tok/s en A100 40 GB; prompt 6.070,08 tok/s y generación 55,78 tok/s en A100 80 GB. En CPU (44 núcleos) no se listan resultados propios, pero se espera un rendimiento idéntico al original (78,90 / 3,23 tok/s) por tener las mismas formas y tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LittleBit-2, 0,55 bpw) | 12B (1,32-1,58 GB empaquetado) | No disponible | 12.089,4 (GGUF: 12.786,8) | Apache 2.0 | Hugging Face |
| gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel | 12B | No disponible | 1.911,4 | No disponible | Hugging Face (misma serie) |
| google/gemma-4-12B-it (original) | 12B | No disponible | 86,5 | No disponible en la información | Hugging Face |

El autor señala que el modelo de la misma serie con menor perplejidad (`...-0.55bpw-channel`, 1.911,4 frente a 86,5) tampoco es utilizable como modelo de lenguaje.

## Limitaciones y advertencias

- **No es utilizable como modelo de lenguaje**: el autor lo declara explícitamente; la perplejidad es 139,7 veces la del original y el texto generado no es aprovechable.
- **Riesgo de alucinación extremo**: con un acuerdo top-1 del 20 % y KL de 5,66 nats por token, la distribución de salida está completamente desviada de la del original.
- **Sesgos**: no documentados en la información proporcionada; al estar a nivel de azar en HellaSwag y Winogrande, no se puede caracterizar su comportamiento sesgado de forma fiable.
- **Restricciones de licencia**: Apache 2.0 en el repositorio, pero el modelo base Gemma tiene sus propios términos de uso que no se detallan aquí.
- **Sin ganancia de compresión en ejecución**: el archivo empaquetado no puede ejecutarse directamente; la conversión a GGUF denso elimina cualquier ventaja de tamaño o velocidad.
- **Perplejidad como métrica engañosa**: el autor advierte de que en este modelo la perplejidad puede bajar bajo ruido de cuantización, por lo que debe leerse junto con KL y acuerdo top-1.
- **Artefacto experimental**: LittleBit-2 es un método experimental y este trabajo lo lleva a su límite; no hay garantía de reproducibilidad fuera de los builds de llama.cpp citados.
- **Contexto e idiomas**: no disponibles, lo que impide evaluar su comportamiento multilingüe o con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.55bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset PawanKrd/claude-fable-5-code: https://huggingface.co/datasets/PawanKrd/claude-fable-5-code
- Dataset victor/fable-5-boeing-747-trace: https://huggingface.co/datasets/victor/fable-5-boeing-747-trace
- Dataset armand0e/claude-fable-5-claude-code: https://huggingface.co/datasets/armand0e/claude-fable-5-claude-code
- Modelo de la misma serie con menor perplejidad: https://huggingface.co/protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel (referenciado en la model card; URL inferida por el nombre)
