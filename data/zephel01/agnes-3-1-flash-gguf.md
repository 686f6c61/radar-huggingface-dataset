# zephel01/Agnes-3.1-Flash-GGUF

## Resumen

Agnes-3.1-Flash-GGUF es una conversión cuantizada en formato GGUF del modelo Agnes-AI/Agnes-3.1-Flash, publicada por el usuario zephel01. El modelo original es un MoE multimodal (texto e imagen) orientado a generación de texto, razonamiento, código y llamadas a herramientas, con aproximadamente 42B parámetros totales y 4,4B activos por token, además de una tabla n-gram de 20B. Esta cuantización Q4_K_M está pensada para GPUs de 32 GB y conserva la capa MTP (drafting especulativo) y el codificador de imágenes.

La relevancia de esta release radica en que permite ejecutar un modelo MoE de 63.175.741.952 parámetros de pesos completos (según metadatos del Hub) en hardware de consumo de gama alta, con un throughput de 266-625 tokens por segundo en una RTX 5090 según las mediciones del autor de la cuantización. El modelo base destaca en coding, agentes y preguntas científicas, aunque presenta un riesgo notable de alucinación factual en comparación con modelos de su clase.

La cuantización se generó con una matriz de importancia centrada en japonés y mantiene licencia Apache-2.0, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (arquitectura `qwen4exp`), 48 capas con bloque de 4 capas repetido 3 veces, más capa MTP y tabla n-gram de 20B |
| Parametros totales | ~42B (63.175.741.952 parámetros según metadatos del Hub) |
| Parametros activos | 4,4B por token |
| Longitud de contexto | No disponible en la información proporcionada (el autor prueba hasta 32K) |
| Tipos de cuantizacion | Q4_K_M (publicada); esquema interno: expertos gate/up Q4_K, down Q5_K; atención, expertos compartidos, hyper-connections, embeddings y salida Q8_0; tabla n-gram Q4_0; indexers y proyecciones de la tabla BF16; norms y routers F32 |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Agnes-3.1-Flash es un modelo de mezcla de expertos (MoE) multimodal con 48 capas y una arquitectura basada en Qwen4-35B-A3B, donde un bloque de cuatro capas se aplica tres veces. El modelo consta de aproximadamente 42B parámetros, de los cuales 4,4B se activan por token, y mantiene además una tabla n-gram de 20B. Dispone de una capa MTP (Multi-Token Prediction) que genera borradores para acelerar la decodificación mediante especulación.

Los datos de entrenamiento del modelo original no están detallados en la información disponible: no se especifica el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La cuantización GGUF se construyó desde el checkpoint oficial BF16, generando una matriz de importancia (imatrix) a partir de 204 fragmentos de 2.048 tokens, mayoritariamente conversaciones en japonés, complementados con texto en inglés, chino, código y matemáticas, ejecutados sobre una conversión Q8_0.

## Capacidades

- Generación de texto, razonamiento y respuestas a preguntas científicas.
- Generación de código y tareas de desarrollo: el autor reporta DeepSWE 1.1 de 73.5 y Terminal-Bench 4.1 de 27.9.
- Capacidad multimodal de entrada: pipeline `image-text-to-text`, con codificador de imágenes incluido en el repo (`mmproj-Agnes-3.1-Flash-BF16.gguf`).
- Soporte de tool calling / function calling según la model card del autor de la cuantización.
- Soporte de agentes y razonamiento multi-paso (el modelo está orientado a tareas de agente).
- Capacidades multilingües en inglés, chino y japonés (el japonés se validó empíricamente con 24 preguntas cortas, todas correctas).
- Decodificación especulativa mediante capa MTP, que acelera la generación.
- Modo "thinking" opcional (el autor de la cuantización menciona pruebas con thinking off).

## Casos de uso

- Generación de código en producción: el modelo obtiene 73.5 en DeepSWE 1.1 y soporta tool calling, lo que permite integrarlo en pipelines de revisión y generación de código con contexto de hasta 32K tokens.
- Agentes autónomos de línea de comandos: con un resultado de 27.9 en Terminal-Bench 4.1, es adecuado para tareas de ejecución de comandos y manipulación de ficheros.
- Análisis de imágenes con texto: el pipeline `image-text-to-text` y el codificador incluido permiten describir imágenes, extraer información de capturas o documentos escaneados.
- Atención al cliente multilingüe (en/zh/ja): el modelo mantiene conversaciones naturales en japonés según las pruebas del autor y soporta contexto largo.
- Asistencia en investigación científica: el 23.8 en HLE-Diamond lo sitúa por encima de Qwen4-35B-A3B (11.1) en preguntas de alta dificultad.
- Generación de JSON estructurado: el autor reporta 494 tok/s en generación de JSON, lo que lo hace viable para extracción de datos estructurados en tiempo real.
- Reescritura y edición de ficheros: 625 tok/s en tareas de reescritura de ficheros, útil en herramientas de refactorización asistida.
- Despliegue en una única GPU de 32 GB: permite servir el modelo en entornos con presupuesto de hardware limitado, con hasta 270-490 tok/s en uso cotidiano.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base (Agnes-AI), comparados con Qwen4-35B-A3B:

| Benchmark | Agnes-3.1-Flash | Qwen4-35B-A3B |
|---|---:|---:|
| DeepSWE 1.1 | 73.5 | 61.8 |
| Terminal-Bench 4.1 | 27.9 | 21.7 |
| HLE-Diamond | 23.8 | 11.1 |
| AA-Omniscience (respuestas correctas) | 39.3 | 18.3 |
| AA-Omniscience (tasa de no alucinación) | 28.0 | 80.0 |

Métricas de calidad de la cuantización Q4_K_M frente a la conversión Q8_0 propia (no frente al BF16 original):

| Modelo | Tamaño | KL (ja / en / code) | KL medio | top-1 | facts | code |
|---|---:|---|---:|---:|---:|---:|
| Este repo | 38.9 GB | 0.037 / 0.030 / 0.019 | 0.029 | 92.7% | 24 / 24 | 10 / 10 |
| Q4_K_M de Numaro | 37.5 GB | 0.040 / 0.032 / 0.020 | 0.031 | 92.0% | 24 / 24 | 10 / 10 |

Throughput medido con Abyss, RTX 5090, Ryzen 9 9950X, greedy, hasta 512 tokens (tok/s):

| Modo | Japonés | chat | código | JSON | reescritura de fichero | prompt (4K / 16K) |
|---|---:|---:|---:|---:|---:|---:|
| Con borradores MTP (por defecto) | 266-292 | 349 | 469 | 494 | 625 | 12.784 / 15.253 |
| Sin MTP | 251-253 | 247 | 265 | 316 | 634 | 14.184 / 18.351 |

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 38,9 GB, de los cuales 11,5 GB corresponden a la tabla n-gram que puede residir en SSD o RAM. Está diseñado para GPUs de 32 GB. Con contexto de 32K algunos expertos no caben en 32 GB y se ejecutan en CPU.
- GPU recomendadas: NVIDIA de 32 GB (RTX 5090, según las pruebas del autor); para GPUs de menor VRAM el autor recomienda la cuantización de Numaro, disponible en tamaños para 16 y 24 GB.
- GPU consumer: sí cabe en consumer GPU de gama alta (RTX 5090 con 32 GB). No se ha probado en AMD.
- Opciones de despliegue: Abyss (v1.3.334 o superior, único runtime probado por el autor); llama.cpp no fue probado; no se mencionan vLLM, Ollama ni TGI para esta cuantización.
- Latencia y throughput estimados: 266-625 tok/s en generación con MTP y 251-634 tok/s sin MTP en una RTX 5090; prompt processing de 12.784-18.351 tok/s según el modo y el tamaño de prompt.
- El repo tiene un total de 40,3 GB (incluyendo el codificador de imágenes de 0,9 GB y la imatrix de 0,5 GB, esta última no necesaria para ejecutar).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|---|
| Agnes-3.1-Flash (base) | ~42B | 4,4B | no disponible | Apache-2.0 | DeepSWE 1.1: 73.5; HLE-Diamond: 23.8 | Hugging Face |
| Agnes-3.1-Flash-GGUF (este repo) | ~42B | 4,4B | no disponible | Apache-2.0 | KL 0.029 frente a Q8_0; 266-625 tok/s en RTX 5090 | GGUF en Hugging Face |
| Qwen4-35B-A3B | ~35B | ~3B | no disponible | no disponible | DeepSWE 1.1: 61.8; HLE-Diamond: 11.1; no alucinación: 80.0 | no disponible |
| Agnes-3.1-Flash Q4_K_M (Numaro) | ~42B | 4,4B | no disponible | Apache-2.0 | KL 0.031; 37,5 GB; disponible en 16 y 24 GB | GGUF en Hugging Face |

## Limitaciones y advertencias

- Riesgo alto de alucinación factual: la tasa de no alucinación en AA-Omniscience es de 28.0 frente a 80.0 de Qwen4-35B-A3B. El modelo tiende a responder incorrectamente cuando no sabe algo en lugar de admitirlo; verificar nombres, fechas y números.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Idiomas: los idiomas oficiales del modelo base son inglés y chino; el japonés no está entre los destacados por el fabricante y solo se ha validado con 24 preguntas cortas.
- Contexto: la longitud máxima de contexto no está especificada; a 32K algunos expertos salen de la VRAM y se ejecutan en CPU, lo que puede provocar diferencias entre ejecuciones.
- Licencia Apache-2.0, sin restricciones conocidas de uso comercial. El crédito del modelo corresponde a Agnes-AI; este repositorio solo contiene la conversión cuantizada.
- El único runtime probado es Abyss v1.3.334 o superior; no se ha validado con llama.cpp ni en GPUs AMD.
- La calidad de la cuantización se midió frente a la conversión Q8_0 propia, no frente al BF16 oficial, por lo que los resultados no son directamente comparables con evaluaciones del modelo original.
- Para GPUs con menos de 32 GB se recomienda la cuantización de Numaro, que también ofrece tamaños de 16 y 24 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zephel01/Agnes-3.1-Flash-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Cuantización alternativa (Numaro): https://huggingface.co/Numaro/Agnes-3.1-Flash-NumaroQ-GGUF
- Repositorio Abyss: https://github.com/zephel01/Abyss
- Issues de Abyss: https://github.com/zephel01/Abyss/issues
