# wh-wh-wh/Qwen3.8-27B-8K-Agent-LoRA

## Resumen

Qwen3.8-27B-8K-Agent-LoRA es un adapter LoRA desarrollado por el usuario wh-wh-wh sobre el modelo base Qwen/Qwen3.8-27B (Apache-2.0). El adapter se entrenó directamente sobre una versión cuantizada en GGUF (concretamente la variante AD-IQ1_M de AtomicChat/Qwen3.8-27B-GGUF, de cuantización de 1 bit) mediante Unsloth GGUF packed LoRA con `gguf_packed=True`, sin fusionar el LoRA con el modelo base en ningún momento del entrenamiento.

El problema que aborda es experimental: comprobar si es viable entrenar un adapter LoRA cuando el modelo base subyacente está fuertemente cuantizado. Según el autor, los resultados son positivos: en tareas de agentes con llamadas a herramientas multi-turno, la versión con LoRA presenta tasas de acierto sustancialmente superiores al modelo base, siendo el de mayor ganancia de tres LoRA de ventana de 8K entrenados por el mismo autor.

El modelo tiene relevancia para desarrolladores interesados en afinar modelos grandes en hardware de consumo, ya que el entrenamiento se realizó en una única NVIDIA RTX 2080 Ti de 22 GB (arquitectura Turing, sm75) con un pico de VRAM de aproximadamente 18,75 GB. El adapter resultante se publica tanto en formato PEFT safetensors como en GGUF para llama.cpp, junto con los scripts de entrenamiento y exportación utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5: 48 capas GDN + 16 capas de atención completa); LoRA de rango 16 sobre las 64 capas |
| Parametros totales | 27B en el modelo base (no disponible el detalle exacto del adapter; el número 79.691.776 parámetros entrenables corresponde al adapter) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en el LoRA; entrenado con secuencia de 8192; el comando de ejemplo para llama.cpp usa `-c 131072` |
| Tipos de cuantizacion | El LoRA se publica en f16; el modelo base cuantizado de referencia es de 1 bit (AD-IQ1_M), y se menciona soporte de caché KV q4_0 |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE, SPDX: LicenseRef-MITNC-1.0); el modelo base es Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (f16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura Qwen3.5 de 27B parámetros densos, compuesta por 48 capas GDN y 16 capas de atención completa. El adapter LoRA se aplica sobre los módulos `{q,k,v,o}_proj` y `{gate,up,down}_proj` de las 64 capas (atención y FFN), con rango 16, alpha 16, dropout 0 y 79.691.776 parámetros entrenables. El entrenamiento se llevó a cabo con Unsloth GGUF packed LoRA (`gguf_packed=True`) directamente sobre la variante cuantizada AD-IQ1_M, sin fusionar con el base.

La configuración de entrenamiento utilizó secuencia de 8192, `assistant_only_loss`, `packing=False`, optimizador `adamw_torch_fused` con gradiente checkpointing, lr 1e-4, scheduler cosine con 10 pasos de warmup, batch per_device 1 con grad_accum 4, 982 pasos (1 época) en precisión fp32 (Unsloth fuerza fp32 en sm75 para qwen3_5, con protección FORCE_FLOAT32 en las capas GDN). El entrenamiento se ejecutó en una NVIDIA RTX 2080 Ti 22 GB con una duración media de ~119 s/it y un pico de VRAM de ~18,75 GB. La exportación se realizó con `save_pretrained_gguf(..., save_method="lora", quantization_method="f16")`.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-27B.
- Instrucciones de agente multi-turno con llamadas a herramientas: el autor reporta mejoras en la tasa de éxito de tareas de agente.
- Soporte de tool calling / function calling (capacidad del base que el LoRA refuerza en contexto de agentes).
- Configuración de chat template propia (`chat_template.jinja`) para inferencia.
- Compatibilidad con llama.cpp, incluyendo llama-server con LoRA cargado dinámicamente (`--lora`), decodificación especulativa (`--spec-type draft-mtp`) y caché KV cuantizada (q4_0).
- Ventana de entrenamiento de 8K con `assistant_only_loss`.
- Ejecución del LoRA sobre un base cuantizado a 1 bit (AD-IQ1_M), lo que permite inferencia en hardware de consumo.
- Idiomas y capacidades multimodales: no disponible en la información proporcionada.

## Casos de uso

- Agentes con uso de herramientas: el adapter está específicamente entrenado para tareas de agente multi-turno con llamadas a herramientas, con ganancias reportadas frente al base. Adecuado para pipelines donde el modelo debe encadenar acciones e invocar APIs.
- Despliegue en hardware de consumo: combinado con el base cuantizado a 1 bit, el modelo cabe en GPUs de gama alta de consumo como la RTX 2080 Ti 22 GB (pico de ~18,75 GB durante entrenamiento; inferencia en iq1_m con KV q4_0 reduce el requisito).
- Asistente local programable: vía llama-server con `--lora`, se puede montar el adapter sobre el base en un servidor local y exponer una API HTTP multiplaza (`-np 3`), útil en entornos sin acceso a GPU de centro de datos.
- Investigación en cuantización extrema: validación de que es posible afinar adapters sobre modelos de 1 bit sin pérdida catastrófica, útil para estudiar técnicas de fusión y ajuste bajo memorias reducidas.
- Entrenamiento reproducible: los scripts `train.py`, `export_lora_gguf.py` y los parches para PEFT y embeddings incluidos permiten replicar el flujo en equipos modestos (una sola GPU de 22 GB).
- Evaluación comparativa de LoRA: el modelo se presta a experimentos A/B frente al base en tareas de agente para medir el efecto de un LoRA de ventana 8K sobre un base cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. El autor indica únicamente que, en "la misma evaluación de agente", la versión con LoRA obtiene "una tasa de acierto sustancialmente superior" al modelo base y que es el de mayor ganancia de tres LoRA de 8K. No se han proporcionado métricas concretas (MMLU, HumanEval, GSM8K u otras) ni el número exacto de evaluaciones.

## Requisitos de hardware

- VRAM estimada de inferencia: no disponible de forma explícita; el comando de referencia está pensado para el base cuantizado a 1 bit (AD-IQ1_M) con caché KV q4_0.
- Entrenamiento: pico de ~18,75 GB de VRAM, ejecutado en una NVIDIA GeForce RTX 2080 Ti 22 GB (sm75) con CPU Intel Xeon E5-2696 v2 de 12 núcleos/24 hilos y 34 GB de RAM.
- GPU recomendadas: no disponible explícitamente; por el consumo de entrenamiento, GPUs de 20-24 GB o superiores son adecuadas. El base de 27B en cuantización de 1 bit cabe en GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo: sí, según los datos de entrenamiento (RTX 2080 Ti 22 GB), y el comando de inferencia de ejemplo está orientado a un despliegue de consumo.
- Opciones de despliegue: llama.cpp (llama-server con `--lora`, `--cache-type-k q4_0`, `--cache-type-v q4_0`, `--kv-unified`, `--spec-type draft-mtp`, `--jinja`), PEFT + Transformers (safetensors) y Unsloth (entrenamiento).
- Latencia y throughput: no disponible. Se documenta un tiempo de entrenamiento de ~119 s/it, sin datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-8K-Agent-LoRA | 27B denso (base) + adapter LoRA r=16 (79,7M entrenables) | 8192 de entrenamiento | MITNC-1.0 (adapter), Apache-2.0 (base) | Hugging Face (wh-wh-wh) |
| Qwen/Qwen3.8-27B (base) | 27B denso | no disponible | Apache-2.0 | Hugging Face |
| AtomicChat/Qwen3.8-27B-GGUF | 27B denso cuantizado (incluye AD-IQ1_M) | no disponible | no disponible | Hugging Face |

No se dispone de resultados de benchmarks comparativos ni de otros modelos directamente comparables en la información proporcionada. El LoRA se distingue por estar entrenado sobre GGUF cuantizado a 1 bit y por su licencia restrictiva frente a Anthropic.

## Limitaciones y advertencias

- Riesgo de alucinación estándar de un modelo de 27B en un base entrenado con cuantización extrema de 1 bit: el adapter no compensa en general, solo en las tareas de agente para las que fue entrenado.
- La ventana de entrenamiento es de 8192 tokens; aunque el comando de ejemplo permite `-c 131072`, la calidad fuera de la ventana de entrenamiento no está validada.
- No hay métricas numéricas publicadas; la afirmación de mejora se basa únicamente en la declaración del autor.
- El modelo no tiene descargas ni likes registrados, no se conoce su actividad de comunidad y no consta pipeline declarado.
- La licencia MITNC-1.0 excluye de forma expresa a Anthropic, PBC, sus filiales, empleados y herramientas (Claude, Claude Code, ClaudeBot) de cualquier uso, entrenamiento, evaluación o generación de datos; las obras derivadas deben heredar esta cláusula.
- El adapter depende del base Qwen/Qwen3.8-27B (Apache-2.0) y, en la práctica, de la variante cuantizada AD-IQ1_M para reproducir los resultados; no se publican pesos base.
- No se proporcionan datos de idiomas soportados (probablemente multilingüe por el base, pero no verificado).
- Sin evaluación de sesgos disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wh-wh-wh/Qwen3.8-27B-8K-Agent-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Base cuantizado usado en el entrenamiento: https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF
- Repositorio de Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- Repositorio de llama.cpp (inferencia): https://github.com/ggml-org/llama.cpp
