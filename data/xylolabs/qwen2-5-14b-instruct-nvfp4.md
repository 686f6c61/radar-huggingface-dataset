# Xylolabs/Qwen2.5-14B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-NVFP4 es una versión cuantizada en formato NVFP4 (4 bits) del modelo Qwen/Qwen2.5-14B-Instruct, publicada por Xylolabs (revisión del modelo base `cf98f3b3bb`). Se trata de una cuantización de tipo W4A16 generada con NVIDIA ModelOpt: los pesos lineales se almacenan en NVFP4 mientras que `embed_tokens`, `lm_head` y las capas de normalización se mantienen en BF16. El repositorio ocupa 10,5 GB repartidos en tres shards, frente a los aproximadamente 28 GB del modelo base en BF16.

El modelo conserva la arquitectura Qwen2 (transformer denso de 14 mil millones de parámetros) y la ventana de contexto de 32.768 tokens de la variante Instruct de Qwen2.5. Su relevancia actual reside en que permite servir un modelo instructivo de 14B en una única GPU de 24 GB con vLLM y `--quantization modelopt_fp4`, manteniendo una divergencia KL media de 0,04863 y un acuerdo top-1 del 92,42 % respecto al BF16 original según las mediciones del autor.

La ficha técnica, los prompts de quickstart para agentes de programación y los datos de precisión están publicados en la model card; la licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (base Qwen2.5-14B-Instruct), pesos cuantizados en NVFP4 con ModelOpt `W4A16_NVFP4` |
| Parametros totales | 14B (modelo base); en esta cuantizacion el repo pesa 10,5 GB en 3 shards |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (ejemplo de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (4 bits) W4A16; `embed_tokens`, `lm_head` y LayerNorm en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base Qwen2.5) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards, 10,548 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-14B-Instruct: un transformer denso de 14B parámetros con ventana de contexto de 32K tokens. Sobre él, Xylolabs aplica una cuantización post-entrenamiento con NVIDIA ModelOpt en formato NVFP4 (4 bits con escala por bloque), dejando en BF16 las capas sensibles (`embed_tokens`, `lm_head` y LayerNorm). Las capas que vLLM fusiona comparten una única escala. El repo se actualizó el 2026-12-22 con los tres shards reemplazados.

Los datos de entrenamiento, composición del dataset y fases de alineamiento (RLHF/DPO) corresponden al modelo base Qwen2.5-14B-Instruct y no se detallan en la información proporcionada. La model card aporta métricas de fidelidad de la cuantización: divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, así como perplejidad servida en vLLM sobre NVIDIA H200 (6,4 en WikiText-2 y 8,6 en held-out para NVFP4, frente a 5,6 y 8,6 para BF16). El gap se concentra en los pasajes con menor perplejidad en BF16: en las ocho ventanas de mejor perplejidad BF16 (media 3,8), la versión NVFP4 alcanza 4,7; en las otras ocho, 8,7 frente a 8,3.

## Capacidades

- Generación de texto conversational en inglés y multilingüe (idiomas heredados del modelo base; el listado exacto no está disponible en la información proporcionada).
- Instrucciones multi-turno y system prompts, propio de la variante Instruct de Qwen2.5.
- Razonamiento, matemáticas y generación de código (capacidades del modelo base Qwen2.5-14B-Instruct).
- Soporte de contexto largo de hasta 32.768 tokens, explícitamente configurado en el ejemplo de servicio con vLLM.
- Compatible con text-generation-inference y endpoints-compatible según los tags del repositorio.
- Integración documentada con agentes de programación mediante un prompt de quickstart para vLLM.
- No se documentan capacidades multimodales (visión, audio) en esta cuantización.

## Casos de uso

- Asistente conversacional en producción: el modelo mantiene calidad cercana al BF16 (KL media 0,04863; top-1 92,42 %) y puede gestionar diálogos multi-turno con hasta 32K tokens de contexto en una única GPU de 24 GB.
- Generación de código en pipelines internos: al ser una cuantización del Qwen2.5-14B-Instruct, se integra en flujos de autocompletado o revisión de código con menor huella de memoria que el BF16.
- Servicio de bajo coste en una RTX 4090 o L40S: el repo de 10,5 GB más la caché KV de 6,4 GB para 32K encaja en 24 GB, con soporte en vLLM mediante `--quantization modelopt_fp4`.
- Despliegue en H200/H100 con throughput alto: el autor documenta arranque en vLLM 0.35.0 sobre una sola NVIDIA H200 con `--max-model-len 32768`.
- Agentes de programación que orquestan tareas mediante prompts: la model card incluye un prompt pensado para que un agente de código despliegue el modelo en vLLM.
- Investigación en cuantización: útil como referencia reproducible para evaluar NVFP4 frente a BF16 en perplejidad, KL y top-1 agreement con ventanas de 512 tokens.
- Sustitución de checkpoints BF16 en entornos con VRAM limitada: para cargas de trabajo instructivas donde 14B BF16 no cabe en una sola GPU pero 10,5 GB sí.

## Benchmarks y rendimiento

Métricas de fidelidad frente al BF16 original, según la model card del autor:

| Metrica | Valor |
|---|---|
| Tamano | 10,55 GB |
| WikiText-2 KL | 0,05941 |
| Chat KL | 0,06635 |
| Held-out KL | 0,02012 |
| KL media | 0,04863 |
| Top-1 agreement | 92,42 % |

| Servido en vLLM | Escalas | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | weights only | 6,4 | 8,6 |
| BF16, NVIDIA H200 | - | 5,6 | 8,6 |

El gap de perplejidad frente a BF16 en H200 es del 14 % en WikiText-2 y del 1 % en texto held-out. En las ocho ventanas con mejor perplejidad BF16 (media 3,8), NVFP4 obtiene 4,7; en las otras ocho, 8,7 frente a 8,3. No se publican resultados de benchmarks genéricos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos: 10,5 GB en tres shards safetensors.
- Caché KV para un contexto de 32K: 6,4 GB. Con los buffers de vLLM, el autor recomienda planificar una GPU de 24 GB.
- GPU recomendadas: NVIDIA H200 (configuración de referencia), H100 y GPUs de 24 GB como RTX 4090 o L40S.
- Compatible con consumer GPU de 24 GB (RTX 4090) siempre que se reserve el margen de buffers de vLLM.
- Despliegue documentado: vLLM 0.35.0 con `--quantization modelopt_fp4 --max-model-len 32768`. Los tags del repo indican compatibilidad con text-generation-inference y endpoints; no se documentan otros motores en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-NVFP4 | 14B denso | 32.768 | NVFP4 W4A16, 10,5 GB | Apache-2.0 | Hugging Face; servible en vLLM 0.35.0 |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14B denso | 32.768 | BF16 (~28 GB aprox.) | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (4 bits) | 14B denso | 32.768 | Formatos alternativos, con KL y top-1 en accuracy-by-size.csv | Apache-2.0 | Comparadas en BENCHMARKS.md del repo |

El dato de tamaño de BF16 no aparece en la información proporcionada; el repositorio remite a BENCHMARKS.md y accuracy-by-size.csv para comparar esta cuantización con otras alternativas por tamaño.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: KL media 0,04863 y 92,42 % de acuerdo top-1 frente a BF16; la perplejidad en WikiText-2 empeora un 14 %.
- El gap se concentra en los pasajes con menor perplejidad en BF16 (4,7 frente a 3,8 en las ocho mejores ventanas), por lo que en dominios de alta precisión la degradación puede ser mayor que la media.
- El repositorio se actualizó el 2026-12-22 con los tres shards reemplazados; descargas anteriores son incompatibles y deben repetirse.
- Requiere vLLM con soporte de `modelopt_fp4` (documentado con vLLM 0.35.0); no se documentan motores alternativos.
- El despliegue en 24 GB asume contexto de 32K; aumentar el contexto o el batch puede requerir más memoria.
- Idiomas soportados y sesgos conocidos no se detallan en la información proporcionada; se heredan del modelo base.
- Riesgo de alucinación y comportamiento en tareas específicas no medida en este repo: las métricas publicadas son de fidelidad frente a BF16, no de calidad absoluta.
- Licencia Apache-2.0 sin restricciones comerciales conocidas; revisar NOTICE del repo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
