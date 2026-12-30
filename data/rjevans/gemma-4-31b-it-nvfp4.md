# rjevans/Gemma-4-31B-IT-NVFP4

## Resumen

`rjevans/Gemma-4-31B-IT-NVFP4` es un checkpoint cuantizado en formato NVFP4 (precisión mixta) del modelo `google/gemma-4-31B-it`, publicado por el usuario rjevans. La cuantización se ha realizado con el flujo compatible con NVIDIA ModelOpt, combinando AWQ-Lite, una etapa Local-Hessian 16x16 y GPTQ-16 sobre las proyecciones de atención y MLP del transformer.

El objetivo es reducir el peso del modelo sin sacrificar precisión: el footprint del bloque de texto baja de aproximadamente 31,5 GB en BF16 a unos 19,30 GB, y el repositorio completo, incluyendo la torre de visión en BF16, ocupa 20,5 GB. A diferencia de otros checkpoints parciales que dejan las proyecciones de atención en BF16, este cuantiza todas las proyecciones de atención y MLP.

Es relevante porque permite desplegar un modelo de 31B en GPUs Blackwell (RTX 50xx) con kernels NVFP4, y en GPUs Ampere/Ada (RTX 30xx/40xx) mediante el modo W4A16, manteniendo compatibilidad directa con vLLM, TensorRT-LLM y el runtime `smiddy`. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (bloque de texto Gemma 4 + torre de vision), segun modelo base |
| Parametros totales | 31B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (MLP W4A4, atencion W4A16_NVFP4), group_size=16; embeddings, torre de vision, RMSNorm y layer_scalar en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) del modelo `google/gemma-4-31B-it`. Se aplica AWQ-Lite con `find_best_smooth_scale` y RMSNorm sin desplazamiento, seguido de una etapa Local-Hessian 16x16 con precision 4/6 y GPTQ-16. Las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) se cuantizan a NVFP4 con `group_size=16` y escalas `weight_scale_2` e `input_scale` compartidas entre gate y up. Las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj` y `o_proj`) usan W4A16_NVFP4 con `group_size=16` y escalas `weight_scale_2` compartidas entre q/k/v o q/k. Los `embed_tokens` vinculados (usados como `lm_head`), la torre de vision, los pesos RMSNorm y `layer_scalar` permanecen en BF16/FP32.

La calibracion se realizo con 128 secuencias de 512 tokens del split `train_sft` de `HuggingFaceH4/ultrachat_200k`, usando la plantilla IT de Gemma 4. No se dispone de informacion sobre el entrenamiento original del modelo base (datos, RLHF/DPO, innovaciones del transformer). El script de cuantizacion es `scripts/quantize_gemma4_nvfp4.py` del repositorio `rje/smiddy`.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredadas del modelo base instruct.
- Capacidades multimodales: el checkpoint conserva la torre de vision en BF16, por lo que mantiene el soporte de vision del modelo base.
- Cuantizacion de precision mixta con dos modos de ejecucion: W4A16 (RTX 30xx/40xx) y W4A4 MLP + W4A16 Atencion (RTX 50xx).
- Compatibilidad directa con vLLM, TensorRT-LLM y el runtime `smiddy`.
- Soporte de tool calling, agentes, modo de razonamiento extendido e idiomas: no disponible en la informacion proporcionada, aunque corresponden al modelo base `google/gemma-4-31B-it`.

## Casos de uso

- Despliegue en produccion con vLLM sobre GPUs Blackwell: el checkpoint NVFP4 reduce el peso de pesos a ~19,3 GB y permite servir el modelo con kernels nativos de cuarta generacion, liberando VRAM para cache KV y batching.
- Inferencia en RTX 4090 o RTX 3090 con modo W4A16: el checkpoint permite ejecutar un modelo de 31B en GPUs de consumo de 24 GB, con perdida de calidad medida de -2,66% en perplejidad frente a BF16.
- Asistentes multimodales con vision: la torre de vision se conserva en BF16, por lo que el modelo puede procesar imagenes junto a texto en tareas de descripcion, extraccion de informacion o VQA.
- Evaluacion comparativa de calidad de cuantizacion: los datos de PPL, KL y acuerdos top-1 frente a BF16 permiten validar el impacto de NVFP4 antes de adoptarlo en produccion.
- Integracion en TensorRT-LLM para baja latencia: el formato NVFP4 es el formato nativo de las GPUs Hopper/Blackwell en TensorRT-LLM, adecuado para servicios con requisitos estrictos de latencia.
- Prototipado con `smiddy`: el runtime ligero asociado permite ejecutar el checkpoint en entornos de pruebas sin un stack de servido completo.
- Investigacion sobre cuantizacion: el recetario (AWQ-Lite + Local-Hessian + GPTQ-16) y el script publicado sirven como referencia reproducible para cuantizar modelos Gemma 4 en NVFP4.

## Benchmarks y rendimiento

Verificacion con el split de evaluacion retenido `HuggingFaceH4/ultrachat_200k (test_sft, plantilla IT de Gemma 4, solo tokens de asistente)`, 26.318 tokens de asistente:

| Modo de precision | PPL asistente | Delta vs BF16 | KL medio vs BF16 | Acuerdo top-1 |
|---|---:|---:|---:|---:|
| BF16 (referencia) | 6.13111 | — | — | — |
| W4A16 (RTX 30xx/40xx) | 5.96780 | -2,66% | 0.019242 | 0.95358 |
| W4A4 MLP + W4A16 Atencion (RTX 50xx) | 5.99649 | -2,20% | 0.033629 | 0.94156 |

Metricas adicionales: similitud coseno minima por tensor de pesos `0.994159` (`model.language_model.layers.0.self_attn.o_proj`); ratio de invarianza BF16 post-AWQ `1.00365`.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso de los pesos es de unos 19,30 GB en el bloque de texto y 20,45 GB incluyendo la torre de vision. A ello hay que sumar la cache KV, cuyo tamano depende del contexto y del batch.
- GPUs recomendadas: Blackwell (RTX 50xx) para el modo W4A4 MLP + W4A16 Atencion; Ampere/Ada (RTX 30xx/40xx, A100, L40S) para W4A16; Hopper/Blackwell (H100, B200) para despliegues con TensorRT-LLM.
- GPU de consumo: cabe en GPUs de 24 GB (RTX 3090, RTX 4090) con margen limitado para cache KV; en GPUs de 16 GB no cabe en este formato.
- Opciones de despliegue: vLLM, TensorRT-LLM y el runtime `smiddy`. No se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rjevans/Gemma-4-31B-IT-NVFP4 | 31B (sin verificar) | no disponible | NVFP4 (W4A4/W4A16) | Apache-2.0 | Hugging Face |
| google/gemma-4-31B-it | 31B (sin verificar) | no disponible | BF16 (original) | Apache-2.0 | Hugging Face |
| Otros checkpoints cuantizados parciales de Gemma 4 31B | 31B (sin verificar) | no disponible | BF16 en atencion + cuantizacion parcial | Apache-2.0 | Hugging Face |

La diferencia principal frente al modelo base es el tamano de pesos (~19,3 GB frente a ~31,5 GB en BF16) y el coste en perplejidad medido (-2,20% a -2,66%). Frente a checkpoints parciales mencionados por el autor, este cuantiza tambien las proyecciones de atencion. No se dispone de datos de benchmarks estandar para comparar el rendimiento en tareas.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: -2,66% de perplejidad en W4A16 y -2,20% en W4A4 MLP + W4A16 Atencion, con acuerdo top-1 frente a BF16 de 0,9536 y 0,9416 respectivamente.
- El recuento de parametros es el del nombre del modelo base y no esta verificado; el tamano de pesos no debe inferirse de ese dato.
- El checkpoint tiene 0 descargas y 0 likes, y fue creado el 2026-12-30: no hay evidencia de uso en produccion ni validacion comunitaria.
- Solo se evalua con el split `ultrachat_200k` en plantilla IT de Gemma 4; no hay evaluaciones en tareas de codigo, matematicas, vision o multilingue.
- La licencia Apache-2.0 se hereda del modelo base; deben respetarse los terminos de Google para `google/gemma-4-31B-it`.
- Los kernels NVFP4 requieren GPUs compatibles; en GPUs sin soporte NVFP4 se usara el modo W4A16, con distinto rendimiento y precision.
- Riesgo de alucinacion, sesgos y limitaciones de idioma y contexto del modelo base: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rjevans/Gemma-4-31B-IT-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio del runtime y scripts de cuantizacion: https://github.com/rje/smiddy
- Dataset de calibracion y evaluacion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
