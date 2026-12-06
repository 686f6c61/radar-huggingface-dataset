# TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ3-mtp

## Resumen

Ternary-Bonsai-2-27B-MLX-oQ3-mtp es una cuantización mixta de precisión (oQ3, 3,70 bits por peso) del modelo Ternary-Bonsai-2-27B de Prism ML, publicada por el usuario TokenAI-zer. El modelo base es una ternarización del VLM híbrido de atención Qwen3.8-27B (27.781.427.952 parámetros), en la que cada peso del lenguaje se reduce a uno de tres valores. Esta build concreta reempaqueta los pesos para MLX con cuantización afín estándar y añade una cabeza de predicción multi-token (MTP) injertada desde Qwen/Qwen3.8-27B, lo que permite decodificación especulativa autoinducida en el runtime oMLX.

El interés de esta ficha reside en que resuelve dos carencias del release oficial en MLX del modelo ternario: la ausencia de torre de visión y la ausencia de MTP. Aquí la torre de visión se conserva intacta en BF16 (333 tensores) y la cabeza MTP (15 tensores, 0,42 B de parámetros) se incorpora sin modificar. El resultado es un modelo image-text-to-text ejecutable en Apple Silicon con MLX sin parches de kernel propietarios, a costa de una pérdida de fidelidad medible frente al original ternario empaquetado a 1,72 bpw.

La relevancia es práctica: demuestra que un modelo ternario sigue beneficiándose de más bits al recuantizarse con grids afines, y que una cabeza MTP entrenada con estados ocultos en precisión completa puede funcionar sobre un backbone ternarizado, aunque con menor tasa de aceptación (44,5-67,4 % frente al ~74 % de una cabeza nativa). Licencia Apache-2.0 y formato MLX safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención con torre de visión y cabeza MTP (familia Qwen3.5/Qwen3.8), pesos ternarios recuantizados a MLX |
| Parámetros totales | 27.781.427.952 (27,78 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ2 (3,00 bpw), oQ3 (3,70 bpw), oQ4 (4,70 bpw), oQ6 (6,70 bpw), oQ8 (8,50 bpw); esta ficha corresponde a oQ3 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (3 shards, 12,91 GiB / 13,86 GB); no compatible con GGUF, llama.cpp, Ollama ni LM Studio |

## Arquitectura y entrenamiento

El backbone procede de Qwen/Qwen3.8-27B, un VLM de 27 B con atención híbrida según la model card del autor. Prism ML lo ternarizó a 1,72 bpw aplicando una rotación de Hadamard por bloques en línea mediante kernels propios de llama.cpp. Esta build no usa esos kernels: recuantiza con cuantización afín estándar de MLX, construyendo la rejilla a partir del mínimo y el máximo de cada grupo. Con 4 niveles sobre un grupo simétrico {−a, 0, +a}, los niveles caen en −a, −a/3, +a/3 y +a, de modo que el cero no es representable pese a ser el valor más frecuente en un tensor ternario; de ahí que incrementar bits reduzca el error de forma monótona.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base. La innovación destacable de esta build es doble: conserva la torre de visión en BF16 sin tocar y añade una cabeza MTP de 15 tensores (0,42 B) tomada sin modificar de Qwen/Qwen3.8-27B, habilitando decodificación especulativa en oMLX ≥ 0.6.4. La fidelidad se midió comparando logits del último token en modo greedy frente a la conversión BF16 del modelo, sobre cinco prompts: KL(bf16‖q) de 0,03478, error relativo máximo de 0,1077, coincidencia top-1 de 5/5 y solapamiento top-5 de 21/25.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con torre de visión conservada en BF16.
- Decodificación especulativa autoinducida mediante la cabeza MTP injertada, con 1,51-2,38 tokens por ciclo medidos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo ocupa 12,91 GiB de memoria unificada para un prompt corto, por lo que encaja en equipos con 32 GB o más y permite ejecutar un VLM de 27 B sin GPU dedicada.
- Aceleración de chat interactivo: con `mtp_enabled` activo en oMLX se midieron 15,9-23,9 tok/s frente a 13,1-13,4 tok/s sin MTP, aproximadamente 1,8× en la ejecución más larga, lo que mejora la latencia percibida en asistentes conversacionales.
- Descripción y análisis de imágenes en local: la torre de visión intacta en BF16 permite tareas image-text-to-text sin enviar imágenes a servicios externos, relevante para flujos con datos sensibles.
- Evaluación de cuantizaciones ternarias: la tabla de variantes oQ2-oQ8 con KL, error relativo y solapamiento top-5 sirve para estudiar cómo se degrada un modelo ternario al recuantizarlo con grids afines.
- Prototipado de decodificación especulativa: el injerto de una cabeza MTP ajena sobre un backbone ternarizado es un caso reproducible para medir tasas de aceptación y ajustar políticas de borrador.
- Despliegue de bajo consumo en estaciones de trabajo macOS: al no requerir kernels personalizados, se integra en oMLX y en `mlx-vlm ≥ 0.7` estándar, simplificando el mantenimiento frente al runtime propietario de Prism ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de fidelidad de cuantización y de velocidad de decodificación especulativa.

| Métrica (oQ3 frente a BF16) | Valor |
|---|---|
| KL(bf16‖q) | 0,03478 |
| Error relativo máximo | 0,1077 |
| Coincidencia top-1 | 5/5 |
| Solapamiento top-5 | 21/25 |
| Bits por peso | 3,70 |
| Tamaño en disco | 12,91 GiB (13,86 GB) |

| MTP (build oQ6, oMLX) | Tokens generados | Borradores aceptados | Tokens/ciclo |
|---|---|---|---|
| Ejecución 1 | 57 | 31/46 (67,4 %) | 2,38 |
| Ejecución 2 | 175 | 57/128 (44,5 %) | 1,51 |
| Ejecución 3 | 470 | 178/364 (48,9 %) | 1,62 |

| Velocidad end-to-end (misma máquina y modelo) | tok/s |
|---|---|
| Sin MTP | 13,1-13,4 |
| Con MTP | 15,9-23,9 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 12,91 GiB libres para prompt corto en oQ3; más para contexto largo. Las variantes van de 10,83 GiB (oQ2) a 27,94 GiB (oQ8).
- Plataforma: Apple Silicon con macOS 15 o superior; construido y probado en Apple M5 Max con 128 GB.
- GPU dedicadas tipo A100, H100 o RTX 4090: no aplicables, el formato MLX safetensors no carga en esas pilas.
- Cabe en GPU de consumo: solo en equipos Apple Silicon con memoria unificada suficiente (32 GB o más para oQ3 con margen).
- Despliegue: oMLX ≥ 0.6.4 para decodificación especulativa con MTP; `mlx-vlm ≥ 0.7` estándar para inferencia simple. No compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: 13,1-13,4 tok/s sin MTP y 15,9-23,9 tok/s con MTP en M5 Max con la build oQ6; no se proporcionan cifras para oQ3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / bpw | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-MLX-oQ3-mtp (esta ficha) | 27,78 B | no disponible | MLX safetensors, 3,70 bpw | Apache-2.0 | Visión + MTP injertado, ejecutable en oMLX/mlx-vlm |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27 B (aprox.) | no disponible | GGUF, 1,72 bpw | no disponible en la información | Requiere kernels propios de Prism ML; release MLX oficial sin visión ni MTP |
| Qwen/Qwen3.8-27B | 27 B (aprox.) | no disponible | BF16 | Apache-2.0 | Modelo original en precisión completa; fuente de la cabeza MTP y de la torre de visión |

## Limitaciones y advertencias

- La cuantización oQ3 introduce pérdida medible: KL de 0,03478 y error relativo máximo de 0,1077 frente a BF16; no es una réplica exacta del modelo original.
- La referencia de fidelidad es la conversión BF16, no el GGUF original de Prism ML; cualquier error en esa conversión se hereda en todas las builds y no aparece en las métricas.
- La cabeza MTP injertada acepta menos borradores que una nativa (~44,5-67,4 % frente a ~74 %), porque fue entrenada con estados ocultos en precisión completa y ahora lee estados ternarizados.
- oQ2 es la única variante que invierte una predicción top-1 en la muestra medida; no debe tratarse como una opción sin coste.
- El formato MLX safetensors no carga en llama.cpp, Ollama ni LM Studio; el despliegue queda restringido a oMLX y mlx-vlm sobre Apple Silicon.
- Sin `mtp_enabled` en oMLX, la cabeza se carga pero la ruta especulativa no se ejecuta, pagando memoria por pesos inútiles.
- Idiomas soportados, longitud de contexto, sesgos y riesgo de alucinación: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Prism ML, pipenetwork ni Alibaba Cloud; conviene verificar la procedencia de los pesos base antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ3-mtp
- Variante oQ2: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ2-mtp
- Variante oQ4: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ4-mtp
- Variante oQ6: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ6-mtp
- Variante oQ8: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ8-mtp
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
