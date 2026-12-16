# patrickbdevaney/GLM-5.3-Flash-REAP50-FP8

## Resumen

GLM-5.3-Flash-REAP50-FP8 es una versión podada al 50 % de expertos del modelo multimodal `zai-org/GLM-5.3-Flash` (familia GLM-5 Next), publicada por el usuario `patrickbdevaney`. El proceso REAP elimina la mitad de los expertos enrutados de cada capa MoE (de 288 a 144, manteniendo top-8 y un experto compartido), reduciendo el recuento de parámetros de 321,3 B a 161,7 B (según el recuento de safetensors) y el tamaño en disco a 157,0 GiB, todo ello conservando el formato FP8 E4M3 del modelo original.

La arquitectura `Glm5NextForConditionalGeneration` combina 45 capas decodificadoras: 34 capas de atención lineal KDA y 11 capas MLA con atención dispersa DSA, más una torre de visión de 24 bloques, con una longitud de contexto de 1.048.576 tokens. La relevancia de esta versión es que permite ejecutar un modelo de ~160 B de parámetros en hardware con menos memoria que el original, aunque el propio autor la marca como **superada** por la v2 y advierte de que la inferencia no ha sido probada en ningún runtime.

Se trata de un checkpoint de investigación reproducible (top-1 agreement de 0,837 frente al modelo sin podar sobre 241.516 tokens), no de una versión recomendada para producción: el autor remite a `GLM-5.3-Flash-REAP50-FP8-v2` o a la variante NVFP4 v2 para trabajo nuevo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Glm5NextForConditionalGeneration` (`glm5_next`): 45 capas (34 KDA linear-attention + 11 MLA con DSA sparse attention), MLP denso en capas 0-2, MoE en capas 3-44, torre de visión de 24 bloques |
| Parámetros totales | 161,7 B (recuento de safetensors tras poda); modelo base: 321,3 B |
| Parámetros activos | No disponible (no calculado por el autor); enrutamiento top-8 + 1 experto compartido, 144 de 288 expertos enrutados por capa |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`); calibración con secuencias de 2.048 tokens |
| Tipos de cuantización | FP8 E4M3 con escalas de bloque 128×128 (expertos, proyecciones MLA, capas densas 0-2); BF16 para atención KDA, indexador DSA, routers, embeddings, `lm_head`, torre de visión y pesos de hiperconexión |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (62 shards, 168.549.039.624 bytes / 157,0 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base `zai-org/GLM-5.3-Flash` emplea una arquitectura híbrida de 45 capas con tamaño oculto 4096: 34 capas de atención lineal KDA (Kernelized/Linear Decoupled Attention) y 11 capas MLA (Multi-head Latent Attention) con atención dispersa DSA (Deep Sparse Attention). Las tres primeras capas usan MLP denso y las 42 restantes son MoE con 288 expertos enrutados, top-8 y un experto compartido. Incorpora además una torre de visión de 24 bloques, lo que lo convierte en un modelo imagen-texto-a-texto. El bloque MTP (Multi-Token Prediction) está ausente en esta versión: no hay tensores de la capa 45 y `num_nextn_predict_layers` es 0.

El proceso de poda aplicado es REAP (expert pruning) en su primera pasada, con un 50 % de expertos eliminados por capa y un reajuste escalar por capa medido el 2026-08-28. No se dispone de datos sobre el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si se empleó RLHF o DPO; tampoco se documenta ninguna innovación de decodificación especulativa más allá de la atención lineal y dispersa mencionada. El autor indica que existen tres selecciones de expertos (v1, v2 y v3) que difieren en el conjunto de 144 expertos conservados por capa, con una coincidencia aproximada del 91 % entre v1 y v2.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprensión de imágenes: torre de visión de 24 bloques integrada en la arquitectura.
- Razonamiento multi-paso y soporte de agentes: el modelo base está orientado a tareas agénticas, aunque esta versión podada no ha sido evaluada en generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado explícitamente para esta versión.
- Modo de pensamiento (thinking): no documentado; la model card no menciona etiquetas think para este checkpoint.
- Atención de contexto largo: hasta 1.048.576 tokens mediante combinación de KDA lineal y MLA con DSA.

## Casos de uso

- Evaluación reproducible de poda de expertos: sirve como línea base para comparar selecciones de expertos (v1 frente a v2/v3) en investigación sobre compresión de MoE, gracias a la métrica de top-1 agreement (0,837) medida de forma teacher-forced.
- Estudio de regímenes de cuantización FP8 en modelos de ~160 B: permite analizar el impacto de escalas de bloque 128×128 en expertos y proyecciones MLA frente a componentes en BF16.
- Investigación sobre atención híbrida lineal/dispersa: al conservar la arquitectura KDA + DSA intacta, es útil para experimentos sobre contexto largo (hasta 1 M de tokens) en entornos con memoria reducida.
- Desarrollo de pipelines de poda y "healing" de pesos: el autor documenta recetas de escalado escalar por capa que pueden reproducirse sobre este checkpoint.
- Pruebas de portabilidad a hardware alternativo: el repositorio asociado incluye recetas (no probadas) para DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD e Intel Arc.
- Referencia para construir variantes GGUF/NVFP4: los pesos v2 de este linaje alimentan builds GGUF para llama.cpp y NVFP4 para dispositivos de 128 GB, por lo que este v1 sirve como punto de partida documentado.
- No se recomienda su uso en producción conversacional ni en tareas de conocimiento general: la evaluación del hermano v2 muestra fallos graves de finalización en ese tipo de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato cuantitativo es la métrica interna de fidelidad tras la poda:

| Métrica | v1 FP8 (este repo) | v2 FP8 | v2 NVFP4 | Base sin podar |
|---|---|---|---|---|
| Top-1 agreement (241.516 tokens held-out, teacher-forced) | 0,8370 | 0,8425 | 0,8386 | 1,000 (referencia) |
| HumanEval+ (retención) | no medido | 94,8 % | no disponible | 100 % |
| MMLU-Pro (sobre 100) | no medido | 44 | no disponible | 84 |

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan 157,0 GiB en disco; la inferencia requiere al menos ~160 GB de VRAM si se carga el modelo completo, más overhead de KV cache (contexto de hasta 1 M de tokens).
- GPU recomendadas: H100/H200/B200 (80-192 GB), o configuraciones multi-GPU. El autor menciona recetas para DGX Spark, RTX 50/40/30-series y rigs multi-GPU, pero sin pruebas realizadas.
- GPU de consumo: no cabe en tarjetas de 24-48 GB en FP8; las variantes NVFP4 (95,9 GiB en v1, 98,2 GiB en v2) apuntan a dispositivos de 128 GB.
- Opciones de despliegue: no probado con `transformers`, vLLM ni SGLang; el autor indica que solo se ha cargado capa a capa con su harness de evaluación en streaming. Para imagen se deben tomar `preprocessor_config.json` y `processor_config.json` del repo v2. Existen builds GGUF (v2) en `GLM-5.3-Flash-REAP50-GGUF` para llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-REAP50-FP8 (v1, este repo) | 161,7 B (podado) | 1.048.576 | Top-1 0,837; sin benchmark generativo | MIT | Hub, inferencia no probada |
| GLM-5.3-Flash-REAP50-FP8-v2 | 160,6 GiB en disco | 1.048.576 | Top-1 0,8425; HumanEval+ 94,8 %; MMLU-Pro 44 | MIT | Recomendado por el autor |
| GLM-5.3-Flash-REAP50-NVFP4-v2 | 98,2 GiB en disco | 1.048.576 | Top-1 0,8386 | MIT | Para dispositivos de 128 GB |
| zai-org/GLM-5.3-Flash (base) | 321,3 B | 1.048.576 | Referencia (MMLU-Pro 84) | MIT | Hub oficial |

## Limitaciones y advertencias

- Checkpoint superado: el autor recomienda explícitamente usar la v2; esta versión se conserva solo como línea base reproducible.
- Inferencia no probada: no se ha servido con ningún runtime; cargar con `transformers`, vLLM o SGLang no está testeado y no se proporciona comando de servicio.
- Falta el bloque MTP: no hay tensores de la capa 45 (`num_nextn_predict_layers` = 0), lo que puede afectar a la decodificación especulativa y al rendimiento.
- Riesgo alto de degradación en generación: aunque esta versión no se midió, el hermano v2 falla al finalizar entre el 44 % y el 72 % de los prompts de conocimiento general e instrucciones (MMLU-Pro 44 frente a 84 del base).
- Archivos de procesador ausentes: no hay `preprocessor_config.json` ni `processor_config.json`; para entrada de imagen hay que tomarlos del repo v2.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe.
- Sesgos: no documentados en la información disponible, pero heredados del modelo base sin evaluación específica tras la poda.
- Licencia MIT: permite uso comercial, pero la falta de evaluación generativa hace desaconsejable su despliegue en producción sin validación propia.
- Parámetros activos no calculados: no se puede estimar con precisión el coste computacional por token.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8
- Versión recomendada v2 FP8: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8-v2
- Versión v2 NVFP4: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4-v2
- Versión v1 NVFP4 (no usar): https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4
- Builds GGUF: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Repositorio de portabilidad: https://github.com/patrickbdevaney/glm-5.3-reap/tree/main/PORTING
- Paper referenciado (arXiv:2510.13999): https://arxiv.org/abs/2510.13999
