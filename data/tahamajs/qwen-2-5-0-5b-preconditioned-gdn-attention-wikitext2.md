# tahamajs/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2

## Resumen

El modelo `tahamajs/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención originales por un mecanismo denominado `preconditioned_gdn_attention` (Gated DeltaNet con precondicionamiento de curvatura) perteneciente al registro de atención de NeuralOps. Lo publica el usuario `tahamajs` dentro del proyecto NeuralOps Attention Zoo, una iniciativa que explora arquitecturas de atención subcuadráticas sobre modelos ya entrenados.

El objetivo es evaluar si es viable reemplazar atención cuadrática por atención lineal con compuerta y precondicionamiento sin reentrenar desde cero, aplicando únicamente destilación de conocimiento en dos etapas sobre WikiText-2. Es relevante como banco de pruebas reproducible para investigar mecanismos de atención híbridos (patrón `hybrid_3_1`, con anclas cuadráticas cada cuatro capas) y para medir el coste de la cirugía en perplejidad.

El resultado publicado es una perplejidad de validación de 64 264,64 en `wikitext-2-raw-v1`, idéntica a la línea base previa a la destilación, lo que indica que las seis iteraciones de destilación no produjeron recuperación medible. El modelo se distribuye únicamente como pesos de atención (`attention_weights.safetensors`, 132,36 MB) que deben cargarse sobre el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido derivado de Qwen2.5-0.5B; 18/24 capas con `preconditioned_gdn_attention` y 6/24 capas de atención cuadrática completa en índices [3, 7, 11, 15, 19, 23] (patrón `hybrid_3_1`) |
| Parametros totales | ~0,5 mil millones (heredados de Qwen2.5-0.5B; no se desglosa el recuento exacto tras la cirugía) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 132,36 MB); requiere cargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar la cirugía de atención antes de cargar los pesos |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B: 24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (`head_dim=64`, GQA con ratio 7:1). Sobre esa base se aplica el patrón `hybrid_3_1`, que sustituye 18 capas por `PreconditionedGDNAttention`, un Gated DeltaNet con precondicionamiento de curvatura que emplea la matriz `P_t = (diag(s_t) + lambda * I)^{-1/2}` para transformar las claves antes de actualizar el estado recurrente `S_t`. Las 6 capas restantes conservan atención cuadrática completa como anclas. El adaptador `QwenAttentionAdapter` gestiona la expansión de cabezas KV (7x) y el contrato de proyección de salida única (`o_proj`).

El entrenamiento consiste en destilación de conocimiento en dos etapas: la etapa 1 (alineamiento con backbone congelado) ejecutó 2 pasos en 60,4 s con pérdida MSE y coseno por capa (peso 0,25) y `lm_head` desactivado; la etapa 2 (destilación de representaciones multicapa) ejecutó 4 pasos en 120,3 s con peso 0,50. En total, 6 pasos de optimización en 181,0 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando un pico de 12 358 MB de VRAM en FP16 con parámetros maestros en FP32. La perplejidad pasó de 64 264,64 (etapa 0, tras la cirugía) a 64 264,64 (final), es decir, delta +0,00: no hubo recuperación.

## Capacidades

- Generación de texto autoregresiva causal (tarea declarada: `text-generation`).
- Conversación multi-turno según los tags del repositorio (`conversational`).
- El módulo `PreconditionedGDNAttention` declara soporte para atención causal, bidireccional, cross-attention, GQA nativo y operador de atención personalizado; no declara soporte RoPE (`supports_rope: N/A`).
- Capacidad multilingüe limitada al inglés según el campo `language`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Debido a la perplejidad extremadamente alta (64 264,64), la calidad de generación es previsiblemente muy degradada respecto al modelo base.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para estudiar el impacto de sustituir atención cuadrática por Gated DeltaNet precondicionado en un modelo pequeño, comparando configuraciones del patrón híbrido.
- Experimentos de destilación de conocimiento: permite evaluar protocolos de alineamiento por capas (MSE + coseno) sobre backbones congelados, dado que el autor publica telemetría detallada de pasos, tiempos y VRAM.
- Banco de pruebas del registro NeuralOps: valida el flujo `apply_qwen_attention_surgery` y la API `load_surgeried_model` para integrar mecanismos de atención alternativos en modelos Hugging Face existentes.
- Docencia y formación en arquitecturas de estado recurrente: ejemplo práctico de cómo se implementa un híbrido 3:1 con anclas cuadráticas y adaptadores de proyección.
- Prototipado de operadores de atención personalizados: útil para desarrolladores que quieran extender `ATTENTION_REGISTRY` con nuevos mecanismos y medir su efecto en perplejidad sobre WikiText-2.
- Evaluación de costes de cirugía: referencia para presupuestar VRAM (12 358 MB en el entrenamiento) y tiempo de ajuste (181 s) antes de escalar el enfoque a modelos mayores.
- No se recomienda para aplicaciones en producción de generación de texto, dado el nivel de perplejidad publicado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | Perplexity | 64 264,64 |

Telemetría de destilación publicada por el autor:

| Metrica / etapa | Valor | Notas |
|---|---|---|
| PPL causal pre-KD (etapa 0) | 64 264,64 | Línea base zero-shot tras la cirugía |
| PPL causal post-KD | 64 264,64 | Perplejidad final de validación |
| Delta de perplejidad | +0,00 | Sin recuperación |
| Etapa 1 (alineamiento con backbone congelado) | 2 pasos (60,4 s) | `lm_head` desactivado; MSE + coseno por capa (0,25) |
| Etapa 2 (KD de representaciones multicapa) | 4 pasos (120,3 s) | MSE + coseno por capa (0,50) |
| Pasos totales / tiempo | 6 pasos / 181,0 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico en GPU | 12 358 MB | FP16 autocast con parámetros maestros en FP32 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 12 358 MB con FP16 autocast y parámetros maestros en FP32. Para inferencia en FP16 de un modelo de ~0,5B se espera un consumo muy inferior, pero el dato no está publicado.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado en la documentación; por tamaño (~0,5B) es plausible en GPUs de consumo, pero no hay dato oficial.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se conocen tiempos de entrenamiento (181,0 s para 6 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WikiText-2 PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2` | ~0,5B | no disponible | 64 264,64 (validación) | MIT | Hugging Face (pesos de atención, 508 descargas) |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | 32 768 tokens (según documentación pública de Qwen2.5) | no disponible en esta ficha | Apache 2.0 (según documentación pública de Qwen2.5) | Hugging Face |
| Otros checkpoints de NeuralOps Attention Zoo | no disponible | no disponible | no disponible | MIT (según el repositorio NeuralOps) | Hugging Face |

La comparativa cuantitativa con alternativas no está disponible en la información proporcionada. La diferencia clave frente al modelo base es la sustitución de 18/24 capas de atención por `preconditioned_gdn_attention`, con una degradación de perplejidad muy severa según el único dato publicado.

## Limitaciones y advertencias

- Perplejidad de validación extremadamente alta (64 264,64), lo que indica una calidad de generación muy degradada; no apto para uso en producción.
- La destilación en dos etapas (6 pasos totales) no produjo mejora medible: delta de perplejidad +0,00.
- El modelo solo soporta inglés según el campo `language`.
- La longitud de contexto efectiva no está documentada; el ajuste se realizó con `seq_len=512`.
- Los pesos distribuidos son únicamente de atención (`attention_weights.safetensors`); es obligatorio descargar y aplicar la cirugía sobre `Qwen/Qwen2.5-0.5B` antes de cargarlos, lo que añade dependencias del repositorio NeuralOps.
- El módulo declara `supports_rope: N/A`, lo que puede afectar a la extrapolación de contexto respecto al modelo base.
- La licencia MIT aplica al checkpoint; el modelo base Qwen2.5-0.5B tiene su propia licencia que debe respetarse.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`).
- Riesgo de alucinación elevado por la degradación del modelo; no se han publicado evaluaciones de sesgo.
- El README incluye una política de uso de IA (TM-AIP v1.1) que conviene revisar antes de reutilizar el trabajo.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
