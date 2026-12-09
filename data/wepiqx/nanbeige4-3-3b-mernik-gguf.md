# wepiqx/Nanbeige4.3-3B-MERNIK-GGUF

## Resumen

Nanbeige4.3-3B-MERNIK-GGUF es una cuantización GGUF del modelo Nanbeige4.3-3B, un transformer denso de 3.000 millones de parámetros desarrollado por Nanbeige y orientado a generación de texto y flujos de agente. Esta versión concreta la publica el usuario wepiqx bajo licencia Apache 2.0 y no es un modelo nuevo: es un artefacto de pesos comprimidos con la herramienta MERNIK, que aplica precisión mixta por tensor guiada por una matriz de importancia (imatrix) y una red de predicción de daño de cuantización.

El interés de esta ficha está en la metodología de cuantización más que en el modelo base. MERNIK v1.0 combina la asignación Gnom v5.3.1 (zero-shot, sin etiquetas KLD medidas del propio Nanbeige) con esquemas de precisión mixta en el formato GGUF de llama.cpp, dando como resultado un fichero de 2.501,9 MiB que reparte 201 tensores entre F32, Q4_K, Q5_K, Q6_K y Q8_0. El autor reporta métricas de perplejidad y divergencia KL sobre wikitext-2 frente a Q4_K_M, Q8_0 y una variante SMSE del mismo tamaño.

Es relevante ahora porque demuestra que es posible generar cuantizaciones de ~2,5 GiB con calidad cercana a Q8_0 en algunas métricas y superior a Q4_K_M en perplejidad, sin necesidad de etiquetas de calibración específicas del modelo. El contexto operativo, el tamaño total de parámetros y los idiomas del modelo base (inglés y chino) son los datos que el autor declara en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura `nanbeige` en llama.cpp) |
| Parámetros totales | 3B (modelo base Nanbeige4.3-3B); 201 tensores, 22 capas físicas |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de `llama-server` usa `-c 8192`) |
| Tipos de cuantización | Mezcla por tensor: F32 (45 tensores), Q4_K (117), Q5_K (5), Q6_K (6), Q8_0 (28); embeddings y output en Q5_K, MTP/router en F16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Nanbeige4.3-3B-MERNIK-Gnom-v531-2500.gguf`, 2.501,9 MiB en disco, payload de tensores 2.498,1 MiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 3B parámetros con arquitectura identificada como `nanbeige` en llama.cpp, 22 capas físicas y 201 tensores. La model card de esta cuantización no detalla el dataset de entrenamiento del modelo original, el número de tokens, ni si hubo RLHF o DPO; esa información correspondería a la model card de Nanbeige/Nanbeige4.3-3B y no se incluye aquí.

La innovación técnica de este artefacto es el pipeline de cuantización MERNIK v1.0 con método Gnom v5.3.1. Se trata de una asignación de precisión mixta por tensor en modo zero-shot: una red `netpred` con esquema `36→48→24→8→1`, entrenada con 5 folds y 3 semillas, predice el daño de cuantización de cada tensor a partir de la imatrix y características del modelo, sin requerir etiquetas KLD medidas sobre Nanbeige. La familia seleccionada es `rl4b` (Spark-4B más un tramo de etiquetas de daño por RL), que no coincide exactamente con Nanbeige; el autor advierte que Gnom zero-shot es más fuerte en modelos densos que en MoE, y Nanbeige4.3-3B es denso. La asignación es bottom-up con pin-small de 5 MiB, y la imatrix se generó con `llama-imatrix` sobre el checkpoint BF16 y datos de calibración. El resultado asigna 117 tensores a Q4_K, 28 a Q8_0, 6 a Q6_K y 5 a Q5_K, con las normas en F32.

## Capacidades

- Generación de texto en inglés y chino.
- Orientación a flujos de agente, según la etiqueta `agent` de la model card.
- Razonamiento y codificación no verificados en esta ficha: no hay benchmarks de tareas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (thinking mode): no disponible.
- Inferencia local en CPU/GPU mediante llama.cpp y forks compatibles.
- Compatible con `llama-cli` y `llama-server` con soporte de arquitectura `nanbeige` y su tokenizer.

## Casos de uso

- Despliegue local en GPU de consumo: el fichero de 2.501,9 MiB permite ejecutar el modelo en tarjetas con 6-8 GB de VRAM usando `-ngl 99` y contexto moderado, útil para prototipado offline sin depender de APIs.
- Servidor de inferencia ligero: `llama-server` con `-c 8192` permite montar un endpoint compatible con la API de OpenAI para aplicaciones de chat o generación de texto en inglés y chino.
- Evaluación de técnicas de cuantización: investigadores pueden comparar Gnom frente a Q4_K_M, Q8_0 y SMSE con el protocolo de perplejidad y KLD descrito, usando wikitext-2 y `llama-perplexity` con `--kl-divergence`.
- Generación de texto asistida en entornos con memoria limitada: al mantener embeddings y output en Q5_K y los tensores de atención más sensibles en Q8_0, es adecuado para tareas de redacción y resumen donde el espacio de VRAM es la restricción principal.
- Agentes conversacionales de bajo coste: la etiqueta `agent` del modelo base sugiere uso en pipelines de múltiples pasos, aunque conviene validar la calidad real con pruebas propias antes de producción.
- Base para fine-tuning ligero o experimentación con LoRA: al ser Apache 2.0 y estar en GGUF, sirve como punto de partida para experimentos de adaptación en entornos con recursos modestos.
- Pruebas de regresión de calidad de cuantización en CI: el fichero y su SHA256 permiten fijar una referencia reproducible para comparar futuras versiones de MERNIK o de llama.cpp.

## Benchmarks y rendimiento

El autor publica métricas de perplejidad y divergencia KL sobre `wiki.test.raw` (wikitext-2-raw), 292 fragmentos, `n_ctx` 1024, semilla 7, con `llama-perplexity -ngl 99`. La referencia Q8_0 se guardó con `save-all-logits` y no es BF16.

| Cuantización | Tamaño (MiB) | PPL | KLD media | KLD mediana | KLD máx. | KLD 99,9 % | KLD 99 % | KLD 95 % | KLD 90 % | RMS Δp % | Same top p % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 2455,5 | 39,877 | 0,2477 | 0,0771 | 33,494 | 12,333 | 3,938 | 0,754 | 0,391 | 10,324 | 81,082 |
| Q8_0 | 4229,3 | 35,972 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| SMSE-2500 | 2501,9 | 35,936 | 0,1449 | 0,0417 | 33,500 | 11,167 | 2,194 | 0,363 | 0,193 | 7,809 | 85,594 |
| Gnom-v531-2500 | 2501,9 | 35,233 | 0,1508 | 0,0456 | 32,846 | 10,798 | 2,277 | 0,399 | 0,211 | 8,047 | 85,106 |

El autor concluye que Gnom gana en PPL, KLD máximo y KLD 99,9 % entre las variantes probadas, mientras que SMSE gana en KLD media, mediana, KLD 99/95/90, RMS y same-top. No hay resultados de HumanEval, GPQA ni otras tareas; el propio autor advierte que la PPL sola es un canario y que importan KLD, tareas y procedencia.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 2.501,9 MiB; con KV cache y buffers de runtime para contexto de 8.192 tokens conviene reservar al menos 4-6 GB de VRAM en total, aunque el autor no da cifras exactas.
- GPU recomendadas: cualquier GPU con 8 GB o más para contexto moderado (RTX 3060 Ti, RTX 4060 Ti, RTX 4070). Para contexto largo o mayor throughput, A100 o H100 no son necesarias por tamaño, pero sí para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB en adelante con cuantización mixta y contexto contenido; en 6 GB puede requerir reducir `-c` o descargar capas a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) y forks compatibles con la arquitectura `nanbeige`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que el rendimiento depende del contexto y del backend, y que el tamaño del fichero no incluye KV cache ni buffers de runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Nanbeige4.3-3B-MERNIK-Gnom (este) | 3B | No disponible | Apache 2.0 | GGUF mixto (2.501,9 MiB) | PPL 35,233; KLD media 0,1508 en wikitext-2 |
| Nanbeige4.3-3B (base BF16) | 3B | No disponible | Apache 2.0 | BF16 / safetensors | Referencia de calidad; sin métricas propias en esta ficha |
| Q4_K_M del mismo modelo | 3B | No disponible | Apache 2.0 | GGUF Q4_K_M (2455,5 MiB) | PPL 39,877; KLD media 0,2477 |
| Q8_0 del mismo modelo | 3B | No disponible | Apache 2.0 | GGUF Q8_0 (4229,3 MiB) | PPL 35,972; KLD 0 como referencia |

No se dispone de comparación con modelos de otros desarrolladores del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: la KLD media de Gnom (0,1508) es superior a la de SMSE (0,1449) y la KLD máxima llega a 32,846, lo que indica colas de degradación en algunos fragmentos.
- El método Gnom es zero-shot y no se calibró con etiquetas KLD específicas de Nanbeige; la familia `rl4b` no coincide con el modelo, por lo que el autor recomienda calibrar por modelo para mejorar la confianza.
- Solo se publica la variante Gnom; no están incluidas SMSE, Q4_K_M, Q8_0, BF16, BF16 de referencia ni los datasets de calibración, lo que limita la reproducibilidad completa.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Riesgo de alucinación inherente a un modelo de 3B, no cuantificado en la información disponible.
- Sesgos conocidos del modelo base: no documentados en esta model card.
- Requiere llama.cpp o un fork con soporte de arquitectura `nanbeige` y su tokenizer; otras herramientas (vLLM, TGI, Ollama) no están confirmadas.
- El contexto máximo real del modelo base no se declara; el ejemplo de servidor usa 8.192 tokens y no debe asumirse como límite oficial.
- Uso comercial permitido por Apache 2.0, pero conviene revisar la licencia y condiciones del modelo base Nanbeige4.3-3B por si añade restricciones adicionales.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/wepiqx/Nanbeige4.3-3B-MERNIK-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio MERNIK: https://github.com/wepiqx/MERNIK
- llama.cpp: https://github.com/ggml-org/llama.cpp
