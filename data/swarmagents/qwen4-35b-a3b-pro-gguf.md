# swarmagents/Qwen4-35B-A3B-Pro-GGUF

## Resumen

Qwen4-35B-A3B-Pro-GGUF es una cuantización GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. El modelo base tiene 56.376.690.560 parámetros totales (unos 56,4 mil millones) con aproximadamente 3 mil millones de parámetros activos por token, lo que explica la nomenclatura A3B. Esta versión concreta la publica el usuario swarmagents bajo licencia Apache 2.0 y está optimizada para despliegue local mediante Ollama y llama.cpp.

La particularidad de esta ficha es su estrategia de cuantización asimétrica denominada Slim-ZeroLoss, que combina precisión mixta con imatrix y preserva la totalidad de los 256 expertos sin poda. Emplea Q8_0 para la columna densa (DeltaNet, QSA, expertos compartidos, embeddings y lm_head), Q5_K para las proyecciones ffn_down de los expertos enrutados y Q4_K/IQ4_XS/IQ3_S para gate/up. El resultado es un único fichero GGUF de 40,78 GiB en disco que requiere unos 20,36 GiB de RAM en inferencia gracias al mapeo en memoria (mmap) de la tabla Engram embebida.

El modelo es relevante para desarrolladores que quieren ejecutar un MoE de gran tamaño en hardware de consumo o en estaciones de trabajo sin GPU de datacenter, manteniendo supuestamente una calidad casi idéntica al modelo original según las métricas de divergencia KL reportadas por el autor. Soporta contexto de 65.536 tokens, decodificación especulativa con MTP y está pensado para flujos de agentes de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con DeltaNet, QSA y expertos compartidos |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens (configurado en Ollama/llama.cpp) |
| Tipos de cuantizacion | GGUF mixto asimétrico: F32/BF16 (routers, norms, conv1d), Q8_0 (columna densa y Engram), Q5_K (ffn_down_exps), Q4_K/IQ4_XS/IQ3_S (gate/up) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único, sin sharding) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida que combina DeltaNet y QSA (atención lineal/estado), junto con expertos compartidos siempre activos y 256 expertos enrutados. La nomenclatura A3B indica que, pese a los 56,4 mil millones de parámetros totales, solo se activan unos 3 mil millones por token, lo que reduce drásticamente el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La model card no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO.

La innovación de esta ficha concreta reside en la cuantización Slim-ZeroLoss: se protegen en F32/BF16 los componentes sensibles (hyper-connections, routers, norms y conv1d), se mantiene la columna densa y la tabla Engram en Q8_0, y solo se rebajan a Q5_K y Q4_K/IQ4_XS/IQ3_S las proyecciones de los expertos enrutados. El autor reporta que esta estrategia preserva los 256 expertos sin poda, a diferencia de variantes como Slim-REAP192, que elimina expertos. Además, el fichero GGUF embebe la tabla per_layer_token_embd en Q8_0, que Ollama y llama-server mapean automáticamente desde SSD a memoria, permitiendo que solo los pesos activos del backbone permanezcan en VRAM o memoria unificada. Se incluye soporte de decodificación especulativa mediante MTP (multi-token prediction) con un borrador de 2 tokens.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento de varios pasos y resolución de problemas matemáticos (el autor reporta 10/10 en su suite de evaluación de matemáticas).
- Generación y edición de código, incluida integración con agentes de código como Claude Code y OpenCode mediante `ollama launch`.
- Soporte de tool calling y function calling (10/10 en la suite de herramientas del autor).
- Capacidad de agente con razonamiento multi-paso y uso de herramientas encadenadas.
- Modo de decodificación especulativa MTP para acelerar la generación.
- Capacidades multilingües: no detalladas en la información disponible.
- Modelo exclusivamente de texto (la model card indica "text-only GGUF"); no soporta visión ni audio.

## Casos de uso

- Agentes de código en local: el modelo se integra con Claude Code y OpenCode vía Ollama (`ollama launch claude --model qwen4-pro`), lo que permite disponer de un agente de programación con contexto de 65.536 tokens sin depender de APIs externas.
- Asistente de programación en IDE o terminal: gracias a su soporte de tool calling y a los 3 mil millones de parámetros activos, ofrece latencia de decodificación de unos 57,9 tok/s en el hardware de referencia del autor, adecuada para completar y revisar código de forma interactiva.
- Automatización de tareas con herramientas: el soporte de function calling permite construir pipelines que consulten APIs, ejecuten comandos o consulten bases de datos dentro de flujos de agentes multi-paso.
- Procesamiento de documentos largos: con 65.536 tokens de contexto puede resumir, extraer información o responder preguntas sobre contratos, informes técnicos o bases de código extensas en una sola pasada.
- Atención al cliente técnica: un MoE con 3 mil millones de parámetros activos mantiene conversaciones multi-turno con contexto amplio a un coste de cómputo moderado, desplegable en una estación de trabajo.
- Razonamiento matemático y análisis cuantitativo: útil para resolver problemas de varios pasos, verificar cálculos o generar explicaciones paso a paso en entornos educativos o de análisis.
- Despliegue en hardware de consumo: al requerir unos 20,36 GiB de RAM en inferencia y mapear la tabla Engram desde SSD, puede ejecutarse en equipos con 24-32 GB de memoria unificada o VRAM, sin GPU de datacenter.

## Benchmarks y rendimiento

Los datos provienen del `EVAL_REPORT.md` del autor y comparan tres variantes de cuantización del mismo modelo base. Las métricas de KLD, Top-1 Match y PPL Delta se miden sobre 25 fragmentos reservados contra la variante de referencia `qwen4-pro`.

| Variante | Pesos activos | GGUF total (SSD) | RAM medida | Decode / Prefill (tok/s) | Mean KLD | Top-1 Match | PPL Delta | Coding | Tools | Math | LongCtx/Know | Total |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| qwen4-pro (referencia) | 20,50 GiB | 40,78 GiB | 20,36 GiB | 57,9 / 771,0 | 0,00000 | 100,00 % | +0,0000 | 10/10 | 10/10 | 10/10 | 10/10 | 40/40 (100,0 %) |
| qwen4-bonsai (Slim-REAP192) | 16,16 GiB | 36,44 GiB | 16,86 GiB | 58,0 / 791,6 | 0,14080 | 92,66 % | +0,1525 | 9/10 | 10/10 | 10/10 | 9/10 | 38/40 (95,0 %) |
| qwen4-lite (Slim-OptiQ) | 16,18 GiB | 36,46 GiB | 16,89 GiB | 60,0 / 819,5 | 0,08460 | 92,96 % | −0,0092 | 9/10 | 10/10 | 10/10 | 10/10 | 39/40 (97,5 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son evaluaciones internas del autor y no son directamente comparables con las de otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 20,36 GiB de RSS medidos para la variante de referencia; el fichero completo ocupa 40,78 GiB en SSD.
- GPU recomendadas: no especificadas por el autor; por el perfil de memoria, encaja en GPUs con 24 GB o más (RTX 3090, RTX 4090, A10G, L4) o en equipos con memoria unificada de 32 GB o más (Apple Silicon de gama alta).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB si se mapea la tabla Engram desde SSD; en GPUs de 16 GB no cabe con esta cuantización.
- Opciones de despliegue: Ollama (versión 0.40.21 o superior) y llama.cpp (`llama-server`). El autor recomienda `OLLAMA_KV_CACHE_TYPE=q8_0`, `OLLAMA_FLASH_ATTENTION=1`, `num_batch 512` y `num_ctx 65536`.
- Latencia y throughput medidos: 57,9 tok/s de decodificación y 771,0 tok/s de prefill en el hardware de referencia del autor (no especificado).
- Almacenamiento: se recomienda SSD para el almacén de modelos de Ollama, ya que la tabla Engram se mapea desde disco.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Qwen4-35B-A3B-Pro-GGUF (esta ficha) | 56,4 B / ~3 B | 65.536 | Apache 2.0 | GGUF único | Cuantización Slim-ZeroLoss, 256 expertos sin poda |
| Qwen4-35B-A3B (base) | 56,4 B / ~3 B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| qwen4-bonsai (Slim-REAP192) | 56,4 B / ~3 B | 65.536 | Apache 2.0 | GGUF | Poda de expertos (192 de 256), menor RAM pero mayor KLD |
| qwen4-lite (Slim-OptiQ) | 56,4 B / ~3 B | 65.536 | Apache 2.0 | GGUF | Cuantización alternativa, menor tamaño con pérdida de calidad moderada |

No se dispone de datos de benchmarks estándar para comparar con modelos de otros fabricantes del mismo tamaño.

## Limitaciones y advertencias

- Modelo solo de texto: no procesa imágenes, audio ni vídeo.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equivalente al del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; las cifras de razonamiento del autor provienen de una suite interna de 10 preguntas por categoría, no de benchmarks estandarizados.
- Las métricas de calidad (KLD, Top-1 Match, PPL Delta) son autoinformadas y no han sido verificadas de forma independiente.
- La cuantización mixta introduce una divergencia respecto al modelo original (KLD de referencia 0,00000 solo para la propia variante de referencia); otras variantes muestran degradación medible.
- Requiere Ollama 0.40.21 o superior y almacenamiento en SSD para el correcto funcionamiento del mmap de la tabla Engram; en discos lentos el rendimiento puede degradarse.
- El repositorio no registra descargas ni valoraciones (0 descargas, 0 likes) en el momento de la consulta, por lo que no hay validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen4-35B-A3B por si imponen condiciones adicionales.
- El uso de decodificación especulativa MTP consume memoria adicional; el autor ofrece un `Modelfile.nomtp` para entornos con RAM ajustada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/swarmagents/Qwen4-35B-A3B-Pro-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
