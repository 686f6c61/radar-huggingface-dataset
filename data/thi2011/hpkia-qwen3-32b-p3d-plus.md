# Thi2011/HPKIA-Qwen3-32B-p3d-plus

## Resumen

HPKIA-Qwen3-32B-p3d-plus es un cartucho binario cuantizado del modelo Qwen3-32B de Alibaba, publicado por el usuario Thi2011 bajo el perfil de compresión Compact (`p3d_plus`) del formato propietario HPKIA. El modelo base Qwen3-32B, originalmente en formato GGUF Q8_0 con un peso de 34,8 GB, queda reducido a un cartucho de 10,76 GB, lo que permite ejecutarlo en GPUs de 16 a 24 GB de VRAM con cuantización agresiva mediante técnicas de cuantización vectorial residual (RVQ) y transformada de Walsh-Hadamard (FWHT).

El interés de esta ficha radica en que demuestra una vía de compresión alternativa a las cuantizaciones estándar (GGUF Q4, AWQ, GPTQ), manteniendo métricas de calidad verificadas en benchmarks de código (HumanEval 75,61 %), matemáticas (GSM8K 78,00 %) y contexto largo (RULER-8K 100 %). No obstante, el modelo depende de un runtime propietario (HPKIA v3.2.2 Native o HPKIA v2.0 en Python con Triton) y no es directamente cargable con herramientas estándar como llama.cpp, vLLM u Ollama.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-32B); cuantización HPKIA con RVQ y FWHT |
| Parametros totales | 32B (modelo base Qwen3-32B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens validados (max_seq=8192 en las pruebas); contexto nativo de Qwen3-32B no disponible en la ficha |
| Tipos de cuantizacion | HPKIA profile Compact (`p3d_plus`), derivado de Qwen3-32B-Q8_0.gguf; cartucho de 10,76 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Cartucho binario HPKIA (`.hpkia`); no es safetensors ni GGUF directamente |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-32B, un modelo denso de 32 mil millones de parámetros desarrollado por Alibaba. Sobre esa base, el autor aplica una cuantización propietaria HPKIA en perfil Compact (`p3d_plus`) con `kd_steps=0`, es decir, sin pasos de destilación de conocimiento durante la compresión. La técnica combina cuantización vectorial residual (RVQ) y transformada de Walsh-Hadamard (FWHT), lo que reduce el peso de 34,8 GB (Q8_0) a 10,76 GB, una ratio de compresión aproximada de 3,2x.

No se dispone de información sobre el dataset de entrenamiento original de Qwen3-32B en la ficha proporcionada, ni sobre si el proceso HPKIA incluye calibración, ajuste fino posterior o corrección de errores. La model card indica que la validación se realizó con `bench_l4.json` en una NVIDIA L4 de 24 GB, con CosSim de chunk 512 de 0,999929, lo que sugiere una fidelidad muy alta respecto al modelo Q8_0 de referencia en prefill.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-32B (capacidades específicas del modelo base no detalladas en la ficha).
- Generación de código: validada con HumanEval al 75,61 % (124/164).
- Razonamiento matemático: validado con GSM8K al 78,00 % (78/100).
- Manejo de contexto largo: RULER-8K al 100 % (12/12) en tareas multi_key y vvar_track.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles (el modelo base Qwen3-32B es texto).

## Casos de uso

- Inferencia de código en GPUs de gama media: el cartucho de 10,76 GB cabe en una NVIDIA L4 de 24 GB con 5,5 GB libres, lo que permite desplegar un modelo de 32B para autocompletado y generación de código en entornos con VRAM limitada, usando el runtime HPKIA v3.2.2 Native.
- Evaluación de técnicas de cuantización: investigadores que comparan RVQ+FWHT frente a GGUF Q4/Q5 o AWQ pueden usar este cartucho como referencia reproducible con métricas publicadas (HumanEval, GSM8K, RULER-8K).
- Procesamiento de documentos largos de hasta 8K tokens: el 100 % en RULER-8K valida tareas de recuperación multi-clave y seguimiento de variables, adecuado para resumen y QA sobre contratos o informes de hasta 8.000 tokens.
- Razonamiento matemático en entornos educativos o de análisis: GSM8K al 78 % permite resolver problemas aritméticos de varios pasos en un servidor con GPU de 16-24 GB, con TTFT de 1,176 s para 512 tokens de prefill.
- Prototipado en Python con Triton: la ruta `python -m engine.v2_triton chat qwen3_32b_p3d_plus.hpkia` permite integrar el modelo en notebooks o scripts de investigación sin compilar el runtime nativo.
- Despliegue en estaciones de trabajo con RTX 4090 o A5000: el cartucho cabe en GPUs consumer de 24 GB, útil para desarrollo local de asistentes de código o análisis de texto sin depender de la nube.
- Benchmarking de latencia en L4: con 9,91 tok/s en decode (2 Triton L4, 8K BF16), es adecuado para tareas batch o interactivas de baja concurrencia donde prima la calidad sobre el throughput.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalles |
|---|---|---|
| HumanEval | 75,61 % | 124 / 164 |
| GSM8K | 78,00 % | 78 / 100 |
| RULER-8K | 100,0 % | 12 / 12 (multi_key + vvar_track) |

Rendimiento en NVIDIA L4 24 GB (datos de la model card):

| Métrica | Valor |
|---|---|
| Tamaño del cartucho | 10.756,03 MB (10,76 GB) |
| VRAM asignada (max_seq=8192, KV BF16) | 14.154,71 MB (5.553,12 MB libres) |
| Prefill (512 tokens, Full) | 435,31 tok/s (TTFT = 1,176 s; Chunk512 CosSim = 0,999929) |
| Decode (2 Triton L4, 8K BF16) | 9,91 tok/s |

No se han publicado en la información disponible resultados comparativos frente a Qwen3-32B en Q8_0, Q4_K_M u otras cuantizaciones, ni frente a modelos de tamaño similar.

## Requisitos de hardware

- VRAM estimada para inferencia: 14.154,71 MB asignados con max_seq=8192 y KV en BF16 en una L4 de 24 GB; el cartucho ocupa 10,76 GB en disco.
- GPU recomendadas: NVIDIA L4 24 GB (validada), GPUs de 16 GB a 24 GB según la model card.
- Cabe en GPU consumer: sí, en modelos de 24 GB como RTX 4090 o RTX 3090; en GPUs de 16 GB el margen es reducido (14,15 GB asignados frente a 16 GB totales).
- Opciones de despliegue: HPKIA v3.2.2 Native (`hpkia.exe` + `hpkia-worker-v3.exe`) o HPKIA v2.0 en Python con Triton (`python -m engine.v2_triton chat qwen3_32b_p3d_plus.hpkia`). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 435,31 tok/s (TTFT 1,176 s para 512 tokens); decode 9,91 tok/s en 2 Triton L4 con 8K BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Qwen3-32B-p3d-plus | 32B | 8192 validados | Cartucho HPKIA (.hpkia), 10,76 GB | Apache-2.0 | Hugging Face + repo GitHub HPKIA |
| Qwen/Qwen3-32B (base) | 32B | no disponible en esta ficha | Safetensors / GGUF según distribución | Apache-2.0 | Hugging Face oficial |
| Qwen3-32B-Q8_0.gguf | 32B | no disponible en esta ficha | GGUF, 34,8 GB | Apache-2.0 | Repos GGUF comunitarios |
| Cuantizaciones GGUF Q4_K_M de Qwen3-32B | 32B | no disponible en esta ficha | GGUF, ~20 GB | Apache-2.0 | Repos GGUF comunitarios |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye referencias a modelos de otros autores. La ventaja principal de HPKIA es el tamaño reducido (10,76 GB frente a 34,8 GB en Q8_0), a costa de requerir un runtime propietario.

## Limitaciones y advertencias

- Dependencia de runtime propietario: el cartucho `.hpkia` no se carga con llama.cpp, vLLM, Ollama ni TGI; requiere HPKIA v3.2.2 Native o HPKIA v2.0 con Triton.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción ni informes independientes de calidad.
- Contexto validado limitado a 8192 tokens: no se ha publicado evaluación en contextos mayores, aunque Qwen3-32B soporta ventanas más amplias.
- Decode lento: 9,91 tok/s en L4 con 2 workers Triton, insuficiente para aplicaciones interactivas de alta concurrencia.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base Qwen3-32B.
- Riesgo de alucinación: no cuantificado en la ficha; los benchmarks publicados (HumanEval, GSM8K, RULER) no miden alucinación.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingüe más allá del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el runtime HPKIA tiene su propia licencia en el repositorio GitHub, no detallada en la ficha.
- Proceso de cuantización sin destilación (`kd_steps=0`): no se documenta el impacto de la compresión en tareas fuera de los tres benchmarks publicados.
- Fecha de creación del repositorio (2026-12-05) y actualización (2026-12-13): metadatos recientes, sin historial de versiones estable.

## Enlaces

- Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen3-32B-p3d-plus
- Repositorio oficial HPKIA: https://github.com/thiag02011/HPKIA
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
