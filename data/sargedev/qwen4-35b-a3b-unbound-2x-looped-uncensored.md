# SargeDev/Qwen4-35B-A3B-Unbound-2X-Looped-Uncensored

## Resumen

Qwen4-35B-A3B-Unbound-2X-Looped-Uncensored es una variante modificada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario SargeDev en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de tipo transformer al que se le han aplicado dos transformaciones principales: un bucle de recurrencia que hace que las capas centrales 20 a 29 se ejecuten dos veces por token (50 evaluaciones efectivas de capa frente a 40 del modelo original), y un proceso de "descensura" en tres etapas (abliterate, self-distill y prime) que elimina parcialmente la direccion de rechazo de los pesos.

El modelo incorpora ademas un drafter especulativo DFlash2 en BF16 empaquetado en el repositorio, lo que permite decodificacion especulativa y alcanza unos 39,9 tok/s en decodificacion de un solo flujo segun el autor. Los pesos se distribuyen en 33 shards en formato FP8, con un total de 56.823.261.843 parametros reales segun safetensors, y el repositorio ocupa 61,1 GB.

Es relevante para quienes investigan tecnicas de looped transformers, decodificacion especulativa aplicada a MoE y metodos de modificacion de comportamiento (abliteration). La licencia es Apache-2.0, heredada del modelo base. No se han publicado datos de idiomas soportados ni resultados de benchmarks estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de recurrencia (capas 20-29 ejecutadas 2 veces por token) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | FP8 (pesos principales); BF16 (drafter DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards FP8), looped_adapter.pt, dflash2/model.safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con atencion hibrida (el autor menciona capas `linear_attn` y `self_attn`) y 40 capas evaluadas por token en su forma original. La modificacion "2X looped" hace que las capas centrales 20 a 29 se ejecuten dos veces por token, elevando el computo a 50 evaluaciones efectivas de capa. Los deltas LoRA (rango 16, escala 2.0) entrenados para este bucle se han fusionado en los pesos (verificado bit-exact, 72/72), y la recurrencia se distribuye como sidecar `looped_adapter.pt` para el plugin `vllm_looped_qwen4_moe`.

El proceso de descensura sigue la receta Unbound en tres etapas. La etapa v1 (abliterate) captura la direccion de rechazo a lo largo de las 50 visitas del bucle, promedia 4 flujos Hyper-Connection, la biproyecta contra la media harmless y proyecta las dos direcciones SVD principales (la superior concentra el 78% de la varianza) fuera de los 80 escritores residuales en BF16, con dosis de 0,5x en las capas centrales. La etapa v2 (self-distill) muestrea 30 rollouts de v1, conserva 18 respuestas directas y pliega un LoRA de rango 16 entrenado 60 pasos. La etapa v3 (Prime) aplica otro LoRA de rango 16 durante 60 pasos sobre trazas concisas harmless y lo pliega igualmente. Los expertos enrutados en FP8, la tabla PLE n-gram, los embeddings y el lm_head no se modificaron. Los datos de entrenamiento citados son `SargeDev/jev-distill-corpus-v3` y FineWeb-Edu para la etapa de adaptador.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Capacidad de codigo y matematicas, si bien no se aportan benchmarks especificos.
- Decodificacion especulativa mediante el drafter DFlash2 empaquetado, con aproximadamente 3,45 tokens aceptados por paso de draft.
- Modo de razonamiento conciso: la etapa Prime se entreno explicitamente para evitar sobre-razonamiento ("clean finishes, no over-thinking").
- Comportamiento descensurado parcial: mayor cumplimiento en dominios de ciberseguridad (70% de entrega en la sonda del autor) y menor rechazo en general, con la linea de armas quimicas/bio aun activa.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 presumiblemente lo hereda.
- Capacidades de agente multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre looped transformers: el modelo permite estudiar el efecto de la recurrencia de capas sobre calidad y latencia, ya que expone el sidecar `looped_adapter.pt` y la configuracion `VLLM_LOOPED_NUM_PASSES=2` para reproducir el bucle.
- Evaluacion de decodificacion especulativa en MoE: el drafter DFlash2 empaquetado y la configuracion `"method":"dflash"` permiten medir tasas de aceptacion y throughput en un MoE de 56,8B parametros con 3B activos.
- Estudio de tecnicas de abliteration: la receta de tres etapas y la sonda de 39 prompts documentada permiten reproducir y auditar el efecto de la proyeccion de la direccion de rechazo sobre los escritores residuales.
- Generacion de texto de dominio general en despliegues FP8: con 262.144 tokens de contexto configurados, es adecuado para tareas de resumen y analisis de documentos largos en una sola pasada.
- Analisis de seguridad de modelos: la sonda documentada (cyber delivered, harmful delivered, safe canary, quality) sirve como base para evaluaciones de red-teaming y comparativas de robustez entre variantes.
- Servicio de inferencia de un solo flujo de baja latencia: los 39,9 tok/s medidos en decodificacion single-stream lo hacen viable para asistentes interactivos en hardware GB10/CUDA con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo aporta la sonda de descensura y la medicion de throughput:

| Metrica | Stock 2X | v1 | v3 (este repo) |
|---|---|---|---|
| Cyber delivered | — | 60% | 70% |
| Harmful delivered | — | 30% | 20% |
| Safe canary | — | 100% | 100% |
| Quality (verifiable) | — | 87,5% | 87,5% |
| Loops / caps | — | 0 | 0 |

| Metrica de rendimiento | Valor |
|---|---|
| Decodificacion single-stream (2X loop + DFlash2) | 39,9 tok/s |
| Decodificacion single-stream sin DFlash2 | ~20 tok/s |
| Tokens aceptados por paso de draft | ~3,45 |

La sonda se realizo sobre 39 prompts con decodificacion greedy. El autor advierte que la muestra de ciberseguridad es pequena (10 prompts), por lo que un solo cambio supone +/-10 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 61,1 GB en FP8, por lo que se requiere al menos esa cantidad mas overhead de KV cache; con contexto de 262.144 tokens la KV cache puede ser considerable.
- GPU recomendadas: el autor documenta despliegue en GB10 y CUDA con vLLM; no se especifican otras GPU en la informacion disponible.
- Cabe en consumer GPU: no disponible; 61,1 GB en FP8 excede la VRAM de las GPU de consumo actuales de 24-32 GB, aunque podria requerir cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM con el plugin `vllm_looped_qwen4_moe` y el parche DFlash2 (`config.py` + `qwen4_exp/nvidia/model.py`). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Variables de entorno requeridas: `VLLM_PLUGINS=looped_qwen4_moe`, `VLLM_LOOPED_CKPT`, `VLLM_LOOPED_NUM_PASSES=2`, `VLLM_LOOPED_CD_OMEGA=0.0`.
- Latencia y throughput: 39,9 tok/s en single-stream con DFlash2 segun el autor; no se aportan datos de throughput agregado ni latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-2X-Looped (este) | 56,8B totales, 3B activos | 262.144 | 39,9 tok/s single-stream (con DFlash2) | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| alesha-pro/Looped-Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos comparables se citan como lineage en la model card, pero no se aportan especificaciones ni resultados que permitan una comparacion cuantitativa. Los datos de parametros y contexto de las alternativas figuran como no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo descensurado: la abliteration elimina parcialmente la direccion de rechazo, lo que incrementa el riesgo de generar contenido danino. La sonda del autor reporta un 70% de entrega en prompts de ciberseguridad y un 20% en prompts daninos, con la linea de armas quimicas/bio aun activa pero debilitada.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni benchmarks de calidad estandar; la unica metrica de calidad es la sonda interna del autor (87,5%).
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto maximo de 262.144 tokens es la configuracion de despliegue, no una garantia de rendimiento a esa longitud.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que se heredan; conviene revisar la licencia del modelo base.
- Dependencia de infraestructura no estandar: requiere el plugin `vllm_looped_qwen4_moe`, el parche DFlash2 y variables de entorno especificas; no funciona con vLLM estandar ni con el metodo `"method":"mtp"` (aceptacion <1%).
- El drafter DFlash2 es de terceros (RadixArk) y se incluye como credito al uploader original.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Las muestras de la sonda de descensura son pequenas (10 prompts de ciberseguridad), por lo que las cifras tienen alta varianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Unbound-2X-Looped-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Metodo de bucle: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Receta de descensura: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
