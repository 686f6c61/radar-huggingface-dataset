# SleeeepyZhou/Qwen4-35B-A3B-Core-6B

## Resumen

Qwen4-35B-A3B-Core-6B es una versión podada y cuantizada del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario SleeeepyZhou. Conserva únicamente el 25 % de los canales ruteados del MoE original (3,89B de parámetros ruteados y ~6,7B lógicos totales) y comprime los expertos ruteados a 6 bits y la tabla PLE a 4 bits, reduciendo el peso en disco a 24,2 GB.

El objetivo es permitir la inferencia de un MoE de gran tamaño en una única GPU de 22 GB (el autor cita una RTX 2080 Ti) manteniendo un contexto usable de hasta 64k tokens, frente a los 1M tokens teóricos del modelo original. Es un estudio independiente de referencia, no una publicación oficial, y se apoya en el enfoque de poda de los cores de parkingsoman.

La relevancia radica en que demuestra una vía práctica de despliegue local de MoE con cuantización mixta por componente (backbone en bf16, expertos ruteados en 6 bits, PLE en 4 bits) y atención dispersa por chunks para contexto largo en VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe_text), transformer con expertos ruteados y tabla PLE |
| Parametros totales | 9.101.032.696 (metadatos del Hub); ~6,7B lógicos según el autor |
| Parametros activos | 3,89B ruteados (25 % de los canales del MoE original) |
| Longitud de contexto | Hasta 1M tokens teóricos (como el original); 64k usables medidos en 22 GB |
| Tipos de cuantizacion | 6 bits en expertos ruteados, 4 bits en tabla PLE, backbone bf16; modos packed, fp16 y cpu |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors + 4 shards PLE), más scripts Python y configs |

## Arquitectura y entrenamiento

El modelo deriva del Qwen4-35B-A3B original mediante poda selectiva de canales ruteados del MoE: se retiene el 25 % de los canales, lo que deja 3,89B de parámetros ruteados y ~6,7B lógicos totales. Sobre esa base podada se aplica cuantización asimétrica: los expertos ruteados se almacenan en 6 bits (12,7 GB empaquetados en GPU por defecto en modo `packed`) y la tabla PLE en 4 bits (12,3 GB repartidos en cuatro shards `ple4-0000{0..3}-of-00004.safetensors`). El backbone permanece en bf16.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la información disponible describe únicamente el proceso de poda y cuantización. Como innovación técnica destacable, el repositorio incluye `CORE_CHUNKED_ATTN=1` (activado por defecto), una atención dispersa por chunks necesaria para contexto largo en GPUs de 22 GB, y un hook opcional de abliteración (`abliteration.json`, `abliteration_dirs.npz`, α0.6). El modelo es solo texto: no incluye la torre de visión del original.

## Capacidades

- Generación de texto en modo one-shot (`run.py`) y conversacional multi-turno (`chat.py`).
- Razonamiento, matemáticas, conocimiento, lógica y código, evaluados en un conjunto held-out de 42 ítems.
- Capacidad de abstención: el conjunto de evaluación incluye ítems de tipo "abstain" y el modelo puntúa 7/8.
- Servidor compatible con OpenAI (`api_server.py`, endpoint `/v1/chat/completions`), lo que habilita integración con clientes que hablan ese protocolo.
- Contexto largo: soporta hasta 1M tokens teóricos y 64k medidos en 22 GB con atención por chunks.
- Modos de ejecución flexibles: `CORE_EXPERTS_MODE=packed` (por defecto, 12,7 GB en GPU), `fp16` (21,4 GB) y `cpu`.
- Hook opcional de abliteración (α0.6) para modificar el comportamiento de rechazo.
- No dispone de visión, audio ni otras modalidades; es estrictamente texto.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en una sola GPU de 22 GB: el modelo cabe en una RTX 2080 Ti con contexto de 64k usando `CORE_EXPERTS_MODE=packed` y `expandable_segments`, lo que permite ejecutar un MoE de gran tamaño sin clúster.
- Servicio de chat compatible con OpenAI: `api_server.py` expone `/v1/chat/completions` en un puerto configurable (por ejemplo 8099), de modo que aplicaciones existentes pueden consumirlo sin adaptadores propietarios.
- Asistentes de código en entornos con VRAM limitada: el modelo obtiene 6/6 en la categoría de código del conjunto held-out, por lo que es adecuado para autocompletado y generación de código en máquinas de desarrollo individuales.
- Razonamiento matemático y lógico en local: 10/10 en matemáticas y 6/8 en lógica en el conjunto de evaluación, útil para tareas de resolución de problemas sin depender de API externa.
- Procesamiento de documentos largos: con 64k tokens usables medidos, puede resumir o analizar contratos, informes o bases de código de tamaño medio en una única pasada.
- Investigación sobre poda de MoE: el repositorio sirve como referencia reproducible para estudiar el impacto de retener el 25 % de canales ruteados con cuantización mixta, comparando 38/42 frente a 42/42 del modelo completo.
- Evaluación de abliteración: el hook opcional (α0.6) permite comparar el efecto sobre el rendimiento (37/42 frente a 38/42) en estudios de alineación.

## Benchmarks y rendimiento

Conjunto held-out de 42 ítems (matemáticas, conocimiento, lógica, código y abstención), decodificación greedy:

| Modelo | Puntuación |
|---|---:|
| Qwen4-35B-A3B (completo) | 42/42 |
| Qwen4-35B-A3B-Core-6B (este core, 6 bits) | 38/42 |
| Core-6B + hook de abliteración (α0.6) | 37/42 |

Desglose del core: matemáticas 10/10, conocimiento 9/10, lógica 6/8, código 6/6, abstención 7/8.

Rendimiento de contexto largo en una RTX 2080 Ti de 22 GB (prefill): 4k en 9,4 s, 8k en 16,4 s, 16k en 36,4 s, 32k en 99 s y 64k en 332 s, con pico de 22,1 GB de VRAM y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,1 GB de pico para contexto de 64k en modo `packed`; 12,7 GB para el backbone y expertos empaquetados; 21,4 GB en modo `fp16`; modo `cpu` disponible para ejecución sin GPU.
- GPU recomendada por el autor: RTX 2080 Ti de 22 GB; cualquier GPU con 22 GB o más debería ser suficiente para 64k.
- Cabe en GPU de consumo: sí, en tarjetas de 22 GB o superiores (RTX 2080 Ti, RTX 3090, RTX 4090). Contextos superiores a 64k requieren más VRAM.
- Opciones de despliegue: scripts propios `run.py` (one-shot), `chat.py` (REPL) y `api_server.py` (servidor compatible con OpenAI); requiere `transformers` con soporte `qwen4_moe` (probado con 5.27.x). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill medido de 9,4 s (4k) a 332 s (64k); no se proporcionan cifras de throughput de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (held-out 42) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base original) | 35B totales, 3B activos (según nombre) | 1M tokens | 42/42 | no disponible | Hugging Face |
| Qwen4-35B-A3B-Core-6B (este) | 9,1B en pesos, ~6,7B lógicos | 1M teóricos, 64k usables en 22 GB | 38/42 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-3B-Reasoning-Core-BF16 (parkingsoman) | ~3B ruteados (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-Core-6B-Uncensored | igual que este core | igual que este core | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un estudio independiente de referencia, no una publicación oficial; la fiabilidad de los resultados depende de un conjunto de evaluación pequeño (42 ítems) y de decodificación greedy.
- La poda al 25 % de canales ruteados provoca una pérdida medible de calidad: 38/42 frente a 42/42 del modelo completo, con mayor impacto en lógica (6/8) y conocimiento (9/10).
- El hook de abliteración reduce adicionalmente la puntuación a 37/42; su uso puede alterar el comportamiento de rechazo de forma no prevista.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad o tasas de alucinación.
- Limitación de contexto: aunque el original soporta 1M tokens, en 22 GB solo se han medido 64k usables; contextos mayores exigen más VRAM.
- Solo texto: no incluye la torre de visión del modelo original, por lo que no admite entradas de imagen.
- Idiomas soportados no documentados en la información disponible; no se puede garantizar cobertura multilingüe.
- Licencia apache-2.0, permisiva para uso comercial, pero el modelo base y las dependencias de `transformers` con `qwen4_moe` deben verificarse por separado.
- No se documenta soporte de tool calling ni de agentes multi-paso; no asumir su disponibilidad en producción.
- Requiere `transformers` 5.27.x con soporte `qwen4_moe`; versiones distintas pueden no cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/SleeeepyZhou/Qwen4-35B-A3B-Core-6B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Core de referencia (parkingsoman): https://huggingface.co/parkingsoman/Qwen4-35B-A3B-3B-Reasoning-Core-BF16
- Contrapartida sin censura: https://huggingface.co/SleeeepyZhou/Qwen4-35B-A3B-Core-6B-Uncensored
