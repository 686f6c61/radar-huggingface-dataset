# peenerbox/Dark-Scarlett-v1.0-26B-A4B-exl3

## Resumen

Dark-Scarlett-v1.0-26B-A4B-exl3 es una cuantización EXL3 de tipo `mul1` del modelo ReadyArt/Dark-Scarlett-v1.0-26B-A4B, un finetune de rol (roleplay) y corte sin censura basado en Gemma-4 26B-A4B, una arquitectura MoE con 26.000 millones de parámetros totales y 4.000 millones activos. La publicación corre a cargo del usuario peenerbox y está pensada específicamente para `xe-serve v0.19.0+` sobre una única Intel Arc Pro B70 de 32 GB con ExLlamaV3.

El interés práctico de esta ficha es que demuestra una receta de cuantización mixta (atención y MLP compartido a 8 bits, los 128 expertos enrutados a 6 bits, `lm_head` a 8 bits y torre de visión y embeddings en BF16) que permite cargar el contexto nativo completo de 256K tokens con caché KV en BF16 sin pérdida dentro de una GPU de consumo profesional de 32 GB, con velocidades de decodificación medidas de entre 77 y 86 tokens por segundo.

El modelo está orientado a generación de texto conversacional multirrol con entrada de imagen (pipeline `image-text-to-text`), con etiquetas de contenido NSFW y sin censura. Se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 23,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma-4, 30 capas, 128 expertos enrutados por capa) |
| Parametros totales | 26B (según nombre del modelo base); 11.907.969.358 parámetros en los pesos publicados en el Hub |
| Parametros activos | 4B (según sufijo A4B del modelo base) |
| Longitud de contexto | 262.144 tokens (256K, nativo) |
| Tipos de cuantizacion | EXL3 con codebook `mul1`, receta mixta: atención 8.0 bpw, MLP compartido 8.0 bpw, expertos enrutados 6.0 bpw, `lm_head` 8 bits, embeddings BF16, torre de visión BF16. 6,13 bpw efectivos excluyendo cabeza; 6,65 bpw efectivos incluyendo embed y visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (exllamav3), safetensors |
| Libreria de inferencia | exllamav3 / xe-serve v0.19.0+ |
| Calibracion | 125 × 4096 tokens (512.000 tokens) |
| Tamaño del repositorio | 23,9 GB |
| Modelo base | ReadyArt/Dark-Scarlett-v1.0-26B-A4B |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de la familia Gemma-4, con 30 capas de atención y 128 expertos enrutados por capa, más MLP compartido. El modelo base es un finetune de rol de ReadyArt sobre Gemma-4 26B-A4B, con orientación a conversación de personajes y sin censura de contenido. No se dispone de datos publicados sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el finetune original.

La innovación técnica destacable de esta publicación es la receta de cuantización EXL3: se mantienen las capas de atención y los MLP compartidos a 8 bits (aproximadamente 1,35 GiB en total), el `lm_head` a 8 bits (aproximadamente 0,69 GiB) para preservar los logits del vocabulario, y se comprimen los 128 expertos enrutados de las 30 capas a 6 bits, buscando una fidelidad de prosa cercana a Q6_K. Los embeddings y la torre de visión se mantienen en BF16; `xe-serve` mantiene automáticamente los embeddings en RAM del host. El resultado son 6,13 bpw efectivos sin contar la cabeza y 6,65 bpw incluyendo embeddings y visión. La cuantización se generó con `exllamav3 v1.7.4` y codebook `mul1`.

## Capacidades

- Generación de texto conversacional multirrol orientada a roleplay y personajes.
- Entrada de imagen (pipeline `image-text-to-text`), con torre de visión cuantizada en BF16.
- Contexto nativo de 256K tokens, apto para conversaciones de rol extensas con historial largo.
- Contenido sin censura (etiquetas `uncensored` y `nsfw`), con ajustes de muestreo recomendados por el autor: `temp = 1.0`, `top_p = 0.92`, `min_p = 0.0`, `top_k = 64`, sin penalizaciones de frecuencia ni presencia.
- Soporte de decodificación especulativa mediante modelo asistente MTP (`gemma-4-26B-A4B-it-assistant`), aunque el autor recomienda desactivarla en este finetune por la baja tasa de aceptación (16,0%).
- Soporte de prefix caching de nivel 2 en `xe-serve` para acelerar turnos sucesivos.
- No hay información disponible sobre soporte de tool calling, function calling, capacidades de agente, razonamiento matemático o modo de pensamiento con etiquetas think.

## Casos de uso

- Roleplay y narrativa interactiva de larga duración: el modelo admite 256K tokens de contexto con caché KV en BF16 sin pérdida, lo que permite mantener personajes, escenas y memoria de conversación en sesiones muy extensas sin truncar el historial.
- Generación de ficción y escritura creativa sin filtros: el finetune está orientado a prosa de rol y contenido sin censura, con ajustes de muestreo calibrados por el autor para este tipo de texto.
- Chat con entrada de imagen en personajes: al soportar `image-text-to-text`, puede usarse para conversaciones de rol donde el usuario adjunta imágenes y el modelo responde en personaje.
- Despliegue en hardware Intel Arc: la receta está optimizada para una única Intel Arc Pro B70 de 32 GB con `xe-serve`, lo que permite servir el modelo completo con contexto nativo en una GPU de consumo profesional.
- Servidor de chat local con API compatible: `xe-serve` expone el modelo en el puerto 8000 con parámetros de muestreo configurables, apto para integrarlo en interfaces de chat propias.
- Evaluación de técnicas de cuantización MoE: la receta mixta (8 bits en atención y MLP compartido, 6 bits en expertos) sirve como referencia reproducible para comparar fidelidad de prosa frente a otras cuantizaciones del mismo modelo base.
- Investigación sobre decodificación especulativa en modelos finetuneados: el caso documentado de 16% de aceptación con el asistente estándar de Gemma-4 es un ejemplo concreto de cuándo la especulación degrada el rendimiento.

## Benchmarks y rendimiento

El autor publica mediciones en vivo con `xe-serve v0.19.0` sobre una Intel Arc Pro B70 de 31,25 GiB, sin visión (`--no-vision`), con pesos en VRAM de 19,74 GiB, embeddings en RAM del host en BF16, `lm_head` en EXL3 a 8 bits y carga en frío de unos 6 segundos:

| Contexto (`--max-seq`) | KV Cache (`--kv-dtype`) | Longitud de prompt | Asistente MTP | VRAM asignada | Prefill | Decodificación medida |
|---:|---|---:|---|---:|---:|---:|
| 128K | bf16 (sin pérdida) | 110 tokens | desactivado | 23,26 GiB / 31,25 GiB | 1.333 tok/s | 85,70 tok/s |
| 256K (máximo nativo) | bf16 (sin pérdida) | 5.202 tokens | desactivado | 25,95 GiB / 31,25 GiB | 3.616 tok/s (1,44 s TTFT) | 77,7–86,2 tok/s |
| 256K | bf16 (sin pérdida) | 110 tokens | `gemma-4-26B-A4B-it-assistant` (K=3) | 27,32 GiB / 31,25 GiB | 1.391 tok/s | 77,83 tok/s (16,0% de aceptación) |

El autor señala que los prompts cortos de unos 110 tokens están limitados por el ancho de banda de memoria en un MoE de 128 expertos, mientras que en contextos de rol reales de varios miles de tokens el prefill escala hasta más de 3.600 tok/s con prefix caching de nivel 2 en turnos posteriores. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,74 GiB de pesos en VRAM con la receta publicada; 23,26 GiB asignados con contexto de 128K y KV en BF16; 25,95 GiB asignados con contexto de 256K y KV en BF16; 27,32 GiB con asistente MTP activado.
- GPU recomendada por el autor: 1× Intel Arc Pro B70 de 32 GB (31,25 GiB utilizables).
- No cabe en GPUs de consumo de 24 GB con contexto completo a 256K y KV en BF16; para contextos menores podría requerir cuantización adicional de la caché KV, dato no publicado.
- Opciones de despliegue: `xe-serve v0.19.0+` sobre ExLlamaV3 (formato EXL3); no se contemplan vLLM, llama.cpp, Ollama ni TGI en la documentación del autor.
- Latencia y throughput medidos: TTFT de 1,44 s con prompt de 5.202 tokens; decodificación de 77,7 a 86,2 tok/s según longitud de prompt; prefill de 1.333 a 3.616 tok/s.
- Carga en frío: aproximadamente 6 segundos.
- Los embeddings en BF16 se mantienen en RAM del host mediante `xe-serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark-Scarlett-v1.0-26B-A4B-exl3 (esta ficha) | 26B totales, 4B activos (MoE) | 256K | 77,7–86,2 tok/s en 1× Arc Pro B70 32 GB; prefill hasta 3.616 tok/s | Apache 2.0 | Hugging Face, formato EXL3 |
| ReadyArt/Dark-Scarlett-v1.0-26B-A4B (base) | 26B totales, 4B activos (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos sin cuantizar |
| Gemma-4 26B-A4B-it (familia base) | 26B totales, 4B activos (MoE) | no disponible | no disponible | no disponible en la información proporcionada | no disponible |

La comparativa se limita a estos tres modelos porque la información proporcionada no incluye otros modelos de la misma categoría con datos verificables. En todos los casos, los datos de rendimiento de las alternativas no están disponibles en la documentación consultada.

## Limitaciones y advertencias

- El modelo está etiquetado como `not-for-all-audiences`, `nsfw` y `uncensored`: genera contenido explícito y sin filtros, lo que exige controles de moderación si se expone a usuarios.
- La cuantización a 6 bits de los expertos enrutados introduce pérdida de precisión frente a los pesos originales; el autor la describe como fidelidad cercana a Q6_K, no como pérdida cero.
- La decodificación especulativa con el asistente estándar de Gemma-4 solo logra un 16,0% de aceptación en este finetune, por lo que degrada la velocidad frente a la decodificación serial; se recomienda desactivarla.
- No hay información disponible sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- No hay información disponible sobre soporte de tool calling, agentes o razonamiento matemático; no debe asumirse que el finetune conserve estas capacidades del modelo base.
- El despliegue documentado depende de `xe-serve v0.19.0+` y de hardware Intel Arc; no se documenta compatibilidad con otros motores de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el contenido NSFW y sin censura puede incumplir políticas de plataformas o requisitos regulatorios según el contexto de despliegue.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin historial de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/peenerbox/Dark-Scarlett-v1.0-26B-A4B-exl3
- Modelo base: https://huggingface.co/ReadyArt/Dark-Scarlett-v1.0-26B-A4B
