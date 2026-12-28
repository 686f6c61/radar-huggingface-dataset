# Xylolabs/Nemotron-3-Nano-4B-GGUF

## Resumen

Nemotron-3-Nano-4B-GGUF es la versión cuantizada en formato GGUF del modelo lingüístico pequeño NVIDIA-Nemotron-3-Nano-4B-BF16, desarrollado por NVIDIA Corporation y convertido por Xylolabs mediante cuantización con tabla de importancia (imatrix) para su ejecución en llama.cpp. El modelo original es un SLM de aproximadamente 3.973 millones de parámetros entrenado desde cero por NVIDIA, diseñado como un modelo unificado para tareas con razonamiento y sin razonamiento: primero genera una traza de razonamiento y luego emite la respuesta final, con la posibilidad de controlar ese comportamiento desde el prompt de sistema.

Este repositorio resulta relevante porque ofrece pesos listos para inferencia local en una GPU de consumo de 8 GB con 32K de contexto (la variante Q8_0, según la model card), junto con una tabla exhaustiva de divergencia KL y acuerdo Top-1 frente al modelo BF16 de referencia, medida en una NVIDIA H200 con llama.cpp. Eso permite elegir el nivel de cuantización en función del compromiso entre tamaño de archivo y fidelidad numérica, algo poco habitual en repositorios cuantizados.

La licencia es la NVIDIA Nemotron Open Model License, que no es una licencia de código abierto estándar y debe revisarse antes de un uso comercial. La fecha de corte de los datos de preentrenamiento es septiembre de 2024.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base transformer; el repositorio solo indica que es un SLM entrenado desde cero por NVIDIA) |
| Parámetros totales | 3.973.556.832 (aprox. 4B), según metadatos del Hub |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K (según la sección de hardware de la model card) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Nemotron Open Model License (licencia "other") |
| Formato de pesos | GGUF (derivados de safetensors BF16 del modelo base) |

## Arquitectura y entrenamiento

El modelo base, NVIDIA-Nemotron-3-Nano-4B-BF16, es un modelo lingüístico pequeño entrenado desde cero por NVIDIA entre diciembre de 2025 y enero de 2026, con datos de preentrenamiento con corte en septiembre de 2024. Está pensado como modelo unificado de razonamiento y no razonamiento: genera una traza de razonamiento antes de la respuesta final y ese comportamiento se puede desactivar mediante prompt de sistema, con una ligera pérdida de precisión. Los detalles concretos de la arquitectura (tipo de bloque, atención, número de capas, composición del dataset de entrenamiento y si hubo RLHF o DPO) no están incluidos en la información disponible.

La contribución de este repositorio es la cuantización con imatrix (tabla de importancia) sobre los pesos BF16 del modelo base (revisión `dfaf35de3e`), generada con llama.cpp. La model card publica mediciones de fidelidad frente al BF16 evaluadas en una NVIDIA H200 con llama.cpp build b13270 y `-ngl 99`, lo que permite cuantificar la degradación de cada variante.

## Capacidades

- Generación de texto conversacional en un solo turno y en múltiples turnos.
- Razonamiento explícito en dos fases (traza de razonamiento y respuesta final), activable o desactivable mediante prompt de sistema.
- Modo sin razonamiento intermedio para respuestas directas, con ligeras pérdidas de precisión.
- Generación de código y matemáticas: no se aportan datos ni evaluación específica en la información disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente (la model card menciona un flujo para agentes de código como consumidor del repositorio, no como capacidad del modelo).
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking con etiquetas think): el modelo base genera trazas de razonamiento controlables por prompt; el nombre exacto de las etiquetas no se detalla en la información disponible.

## Casos de uso

- Inferencia local en GPU de consumo: la variante Q8_0 (4,23 GB) cabe en una GPU de 8 GB con 32K de contexto, lo que permite ejecutar el modelo en una RTX 3060/4060/4070 sin servidor dedicado.
- Evaluación de modelos con razonamiento controlable: al poder desactivar la traza de razonamiento desde el prompt de sistema, se puede elegir entre latencia baja (respuesta directa) y mayor precisión analítica en el mismo peso.
- Integración en pipelines con llama.cpp: el repositorio se invoca directamente con `llama-cli -hf Xylolabs/Nemotron-3-Nano-4B-GGUF:Q4_K_M`, y la model card está marcada como `endpoints_compatible`, lo que facilita su uso en servicios compatibles con la API de Hugging Face Inference Endpoints.
- Despliegue en entornos con memoria limitada: las variantes por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M) ocupan entre 2,18 y 2,41 GB y están destinadas expresamente a equipos con poca memoria.
- Selección de cuantización basada en métricas: la tabla de KL y Top-1 frente a BF16 permite elegir de forma objetiva entre Q4_K_M (KL medio 0,00939, Top-1 94,99%) y Q8_0 (KL medio 0,00069, Top-1 98,64%) según la tolerancia a la pérdida de calidad.
- Prototipado de asistentes conversacionales de bajo coste: un SLM de 4B con contexto de 32K y licencia corporativa resulta adecuado para demos y entornos de desarrollo antes de escalar a un modelo mayor.
- Uso como componente en aplicaciones de código: la model card define un flujo pensado para que un agente de código ejecute el modelo en llama.cpp, aunque no se detallan métricas de generación de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publica la fidelidad de cada cuantización frente al modelo BF16, medida en NVIDIA H200 con llama.cpp b13270 y `-ngl 99`:

| Cuantización | Fichero | Tamaño | KL WikiText-2 | KL chat | KL held-out | KL medio | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | `Nemotron-3-Nano-4B-Q8_0.gguf` | 4,23 GB | 0,00073 | 0,00059 | 0,00076 | 0,00069 | 98,64% |
| Q6_K | `Nemotron-3-Nano-4B-Q6_K.gguf` | 3,93 GB | 0,00112 | 0,00094 | 0,00113 | 0,00106 | 98,26% |
| Q5_K_M | `Nemotron-3-Nano-4B-Q5_K_M.gguf` | 3,09 GB | 0,00450 | 0,00402 | 0,00462 | 0,00438 | 96,67% |
| Q5_K_S | `Nemotron-3-Nano-4B-Q5_K_S.gguf` | 3,04 GB | 0,00490 | 0,00436 | 0,00507 | 0,00478 | 96,49% |
| Q4_K_M | `Nemotron-3-Nano-4B-Q4_K_M.gguf` | 2,84 GB | 0,00964 | 0,00890 | 0,00962 | 0,00939 | 94,99% |
| Q4_K_S | `Nemotron-3-Nano-4B-Q4_K_S.gguf` | 2,77 GB | 0,01046 | 0,00958 | 0,01040 | 0,01015 | 94,84% |
| IQ4_XS | `Nemotron-3-Nano-4B-IQ4_XS.gguf` | 2,41 GB | 0,02230 | 0,01911 | 0,02289 | 0,02143 | 92,60% |
| Q3_K_M | `Nemotron-3-Nano-4B-Q3_K_M.gguf` | 2,40 GB | 0,04025 | 0,03566 | 0,04177 | 0,03923 | 90,28% |
| IQ3_XXS | `Nemotron-3-Nano-4B-IQ3_XXS.gguf` | 2,23 GB | 0,04960 | 0,05323 | 0,04752 | 0,05011 | 89,09% |
| IQ2_M | `Nemotron-3-Nano-4B-IQ2_M.gguf` | 2,18 GB | 0,08064 | 0,08136 | 0,08137 | 0,08113 | 86,46% |

Las variantes marcadas en la model card con asterisco (las situadas por debajo de 4,5 bpw) están indicadas para configuraciones con memoria limitada. El repositorio remite a `BENCHMARKS.md`, `accuracy-by-size.csv` y a una tabla comparativa con cuantizaciones rivales que no están incluidas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: entre 2,18 GB (IQ2_M) y 4,23 GB (Q8_0) solo para los pesos; hay que añadir la caché KV para el contexto deseado.
- La model card indica que Q8_0 cabe en una GPU de 8 GB con 32K de contexto.
- GPU recomendadas: la medición de referencia se hizo en NVIDIA H200 con `-ngl 99`; para uso local, cualquier GPU consumer con 8 GB o más es suficiente para Q8_0 con contexto de 32K, y las variantes Q4/Q5 (2,77-3,09 GB) amplían el margen para GPUs de 4-6 GB.
- Despliegue: llama.cpp (`llama-cli -hf Xylolabs/Nemotron-3-Nano-4B-GGUF:Q4_K_M`), compatible con las herramientas del ecosistema GGUF (llama-server, Ollama, LM Studio); el repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible datos de rendimiento de tareas para comparar con modelos de la misma categoría. Comparativa estructural con otras cuantizaciones del mismo modelo base y con el original:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B-GGUF | 3,97B | 32K | NVIDIA Nemotron Open Model License | GGUF en Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 3,97B | No disponible | NVIDIA Nemotron Open Model License | Safetensors BF16 en Hugging Face |
| Otros modelos GGUF de ~4B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los datos de preentrenamiento tienen corte en septiembre de 2024, por lo que el modelo no contiene información posterior a esa fecha.
- La licencia NVIDIA Nemotron Open Model License no es una licencia de código abierto estándar: exige revisar sus términos (incluida la licencia empresarial enlazada por NVIDIA) antes de cualquier uso comercial o redistribución.
- La tabla de fidelidad muestra caídas claras por debajo de 4,5 bpw: IQ4_XS (KL medio 0,02143, Top-1 92,60%) e IQ2_M (KL medio 0,08113, Top-1 86,46%) degradan la salida de forma apreciable frente a BF16.
- No se dispone de datos sobre sesgos, idiomas soportados ni evaluación de alucinación; un SLM de 4B con razonamiento activado tiene un riesgo de alucinación y de trazas de razonamiento erróneas que debe validarse antes de usar en producción.
- El modo sin razonamiento reduce la precisión según la propia model card.
- La model card no detalla arquitectura, dataset de entrenamiento ni procesos de alineación (RLHF/DPO), lo que limita la reproducibilidad técnica.
- El tamaño del repositorio (29,1 GB) incluye todas las cuantizaciones, no solo el fichero que se descargue.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-gguf/
- Repositorio oficial de llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Página de desarrollo de Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Colección de datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Colección de datasets de post-entrenamiento v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Referencias arXiv asociadas al repositorio: arxiv:2511.16664, arxiv:2504.03624, arxiv:2512.20856, arxiv:2512.20848, arxiv:2412.02595
- Ficheros de benchmarks del repositorio: `BENCHMARKS.md`, `accuracy-by-size.csv` (en https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-GGUF)
