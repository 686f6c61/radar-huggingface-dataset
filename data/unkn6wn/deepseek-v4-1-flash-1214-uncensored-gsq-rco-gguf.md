# Unkn6wn/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `Unkn6wn` a partir de los pesos GSQ-RCO de AtomicChat, a los que se ha aplicado una edición de tipo abliteration (eliminación de la dirección de rechazo) mediante la fusión de un adaptador de rango uno. El resultado es una variante "uncensored" del modelo flash de DeepSeek orientada a ejecución local en `llama.cpp` y en el motor Atomic Chat.

El repositorio ofrece seis builds GGUF en formato de 7 shards cada uno, con tamaños que van de 222,88 GB (IQ2_XXS con tabla Engram Q3_K) a 303,70 GB (Q2_K-Fast con tabla Engram IQ4_NL), lo que evidencia un modelo base de escala muy grande y una arquitectura con componentes diferenciados (bloques con `attn_output_b`, `ffn_down_shexp`, expertos enrutados y proyecciones `engram_kv`). El repo completo ocupa 902,1 GB e incluye el LoRA standalone y el proyector de visión opcional.

La relevancia práctica es limitada pero clara: permite probar el modelo DeepSeek V4.1 Flash sin filtros de rechazo en entornos locales con hardware de gama muy alta, y documenta de forma transparente el proceso de fusión (82 de 122 pares de tensores, escala 2,0, aritmética FP32). El propio autor advierte de que solo existe verificación de generación textual sobre una de las seis builds (IQ2_XXS), con resultados parciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados y proyecciones Engram (según la estructura de tensores descrita: 40 bloques, expertos enrutados, `ffn_down_shexp`, `engram_kv`) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; el tamaño del repo es 902,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`, no un máximo documentado) |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ1_M, IQ2_XS, Q2_K-Fast; tablas Engram en Q3_K, Q2_K e IQ4_NL; filas editadas en Q5_K |
| Idiomas soportados | no disponible (la prueba de generación respondió en inglés a un prompt inicial en ruso) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible; LoRA GGUF opcional) |

## Arquitectura y entrenamiento

Los metadatos del repositorio describen una arquitectura de transformer con 40 bloques, expertos enrutados (*routed experts*) y proyecciones Engram. El proceso de edición se aplicó sobre los pesos GSQ-RCO del modelo base: se fusionó un adaptador de rango uno de 122 pares de tensores, de los cuales se aplicaron 82 (40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`), a escala 2,0 y en aritmética FP32, convirtiendo las filas editadas a Q5_K. Los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales.

La edición se presenta como una abliteration basada en dirección de rechazo (*refusal-direction*), con el objetivo de reducir respuestas de rechazo del modelo alineado. Shards 1–3 son idénticos al modelo base y shards 4–7 contienen las modificaciones. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; no disponible.

## Capacidades

- Generación de texto conversacional en modo chat (etiqueta `atomic-chat`, plantilla Jinja habilitada con `--jinja`).
- Capacidad multimodal declarada por el autor: "local con texto e imágenes", mediante un proyector de visión opcional no incluido en los tamaños listados.
- Generación con `llama-server` y el motor Atomic Chat (integración GGUF nativa).
- Funciones de decodificación rápida mediante un modelo draft opcional DSpark (decodificación especulativa) no incluido en los tamaños listados.
- Comportamiento "uncensored" por abliteration, orientado a reducir rechazos en prompts sensibles.
- Tool calling / function calling: no disponible en la documentación.
- Modo razonamiento explícito o thinking mode: no disponible en la documentación.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la documentación.
- Soporte multilingüe: no disponible; en la única prueba observada el modelo respondió en inglés a un prompt en ruso.

## Casos de uso

- Evaluación local de DeepSeek V4.1 Flash en entornos controlados: ejecutando `llama-server` con los 7 shards de una build y `-ngl 99`, se puede inspeccionar el comportamiento del modelo sin dependencia de API externa, útil para investigadores que estudian efectos de la abliteration.
- Investigación sobre alineación y direcciones de rechazo: la edición documentada (82 tensores, escala 2,0) permite reproducir y comparar el comportamiento del modelo stock frente al editado, por ejemplo midiendo tasas de rechazo en conjuntos de prompts de evaluación.
- Prototipado de conversación multimodal: aunque el proyector de visión es opcional y no está incluido en los tamaños, el modelo está pensado para ser usado "con texto e imágenes" en Atomic Chat, lo que sirve para pruebas internas de asistentes que describen imágenes.
- Generación de texto de larga extensión en pipelines de investigación: con 8192 tokens de contexto en el ejemplo de ejecución y `llama-server`, se pueden lanzar experimentos por lotes para estudiar la coherencia del modelo, aunque el autor reporta repeticiones en la única prueba observada.
- Banco de pruebas de cuantizaciones GGUF de extrema compresión: comparar IQ1_M, IQ2_XS, IQ2_XXS y Q2_K-Fast sobre la misma base es un caso útil para medir degradación de calidad a 1–2 bits por peso.
- Integración en una estación de trabajo con una A100 80 GB y offload a CPU: el autor valida precisamente ese escenario (offload + librerías de compatibilidad CUDA 13), por lo que es un caso realista para pruebas puntuales de prompts y verificación de formato de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación reportada es cualitativa: la build IQ2_XXS respondió correctamente que París es la capital de Francia, pero contestó en inglés a un prompt inicial en ruso y mostró repeticiones. Las otras cinco builds no tienen prueba de generación en esta revisión.

## Requisitos de hardware

- El tamaño de descarga por build es de 222,88 GB a 303,70 GB, lo que implica requisitos de memoria y almacenamiento muy altos; el repositorio completo ocupa 902,1 GB.
- El autor valida la build IQ2_XXS en una A100 80 GB con offload a CPU y librerías de compatibilidad CUDA 13, usando Atomic Engine atomic-v0.1.66-r7 (Linux CUDA 13, Maya DS4 1.2.16).
- No cabe en GPUs de consumo (RTX 4090, 3090, etc.): los tamaños de fichero descartarían esa opción salvo offload masivo a CPU y NVMe, sin datos de latencia.
- La desactivación de capas en GPU se controla con `-ngl 99` en `llama-server`; el autor indica que Maya DS4 soporta tablas Engram IQ4_NL, mientras que las builds compactas con tabla Q2_K o Q3_K requieren `llama.cpp`.
- Opciones de despliegue documentadas: `llama-server` (llama.cpp) y Atomic Chat / Atomic Engine. vLLM, TGI y Ollama no están mencionados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base, `deepseek-ai`) | no disponible | no disponible | no disponible | no disponible | Modelo base sin edición; referencia para comparar efectos de la abliteration |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | MIT | Pesos GSQ-RCO sin edición; base sobre la que se fusionó el LoRA |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | MIT | Versión anterior de la serie Uncensored (Flash 1017) |
| DeepSeek-V4.1-Flash-1214-Uncensored-LoRA (LoRA standalone) | no disponible | no disponible | no disponible | MIT | Adaptador de rango uno que no debe cargarse si ya se usa la build fusionada |

No hay datos de benchmarks ni de parámetros en la información disponible para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- No hay benchmarks publicados; el único test de generación reportado mostró repetición de texto y cambio de idioma no solicitado (inglés ante un prompt en ruso).
- Solo la build IQ2_XXS fue probada en esta revisión; las otras cinco builds (IQ1_M, IQ2_XS, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K, Q2_K-Fast) no tienen prueba de generación.
- La abliteration mediante dirección de rechazo degrada la alineación de forma deliberada y puede aumentar la generación de contenido dañino o inexacto; no se documenta ninguna evaluación de seguridad posterior.
- Las cuantizaciones de 1–2 bits por peso (IQ1_M, IQ2_*) conllevan pérdida de calidad no cuantificada.
- No se debe cargar el LoRA standalone si se usa una de las builds fusionadas: aplicarlo de nuevo altera también los expertos enrutados, que la fusión dejó intactos.
- La prueba del autor usó offload a CPU y librerías de compatibilidad CUDA 13, por lo que el rendimiento nativo sin esas precauciones no está caracterizado.
- Idiomas soportados y comportamiento multilingüe no están documentados.
- La licencia MIT es permisiva y permite uso comercial, pero la información no incluye avisos adicionales sobre uso responsable.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el mismo día de la consulta: no hay evidencia externa de uso en producción.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Unkn6wn/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos GSQ-RCO (AtomicChat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Versión anterior Uncensored (Flash 1017): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Atomic Engine (release atomic-v0.1.66-r7): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- X/Twitter de Atomic Chat: https://x.com/atomic_chat_hq
- Acceso vía API (aimlapi): https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored?utm_campaign=deepseek-v4-1-flash-1214-uncensored&utm_medium=referral&utm_source=huggingface&utm_content=deepseek-v4.1-flash-1214-uncensored-gsq-rco-gguf_btn
- Checksums SHA-256: https://huggingface.co/Unkn6wn/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Detalles de fusión (`merge.json`): https://huggingface.co/Unkn6wn/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/cards/merge.json
