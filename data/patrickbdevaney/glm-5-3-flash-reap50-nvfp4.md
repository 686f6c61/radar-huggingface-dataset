# patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4

## Resumen

GLM-5.3-Flash-REAP50-NVFP4 es una build cuantizada en NVFP4 de un modelo derivado de `zai-org/GLM-5.3-Flash` al que se le ha aplicado una poda del 50 % de expertos enrutados mediante la técnica REAP (expert pruning sobre arquitecturas MoE). El modelo base es un transformer multimodal de tipo `glm5_next` con 45 capas de decodificador (34 de atención lineal KDA y 11 de MLA con atención dispersa DSA), torre de visión de 24 bloques y 321,3 B de parámetros en FP8; tras la poda conserva 161,7 B de parámetros y 144 de los 288 expertos enrutados por capa.

La ficha corresponde a la versión v1, publicada por `patrickbdevaney` y marcada explícitamente como obsoleta y no apta para uso. El autor documenta un defecto conocido de escalado en la ruta MoE (ganancia de primer momento de 0,69 frente al valor medido de 0,9111, lo que deja la contribución MoE aproximadamente 0,76× por debajo de lo debido en las 42 capas MoE) y recomienda emplear la versión v2. Es relevante ahora como caso de estudio de cuantización NVFP4 con `compressed-tensors` y de evaluación de poda REAP en modelos MoE de gran tamaño, no como artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Glm5NextForConditionalGeneration` (`glm5_next`): 45 capas de decodificador (34 KDA linear attention + 11 MLA con DSA sparse attention), 24 bloques de torre de visión, hidden size 4096 |
| Parametros totales | 161,7 B tras poda (recuento de elementos del maestro FP8 v1); el modelo base tiene 321,3 B según el recuento de safetensors |
| Parametros activos | No disponible (routing top-8 + 1 experto compartido; no se publica el número de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | NVFP4 weight-only (group size 16, escalas de grupo FP8 E4M3 y escala global F32) en expertos enrutados y compartidos; BF16 en atención KDA y MLA, indexador DSA, capas densas 0-2, routers, embeddings, `lm_head`, torre de visión y pesos de hyper-connection. Sin tensores `input_scale` |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | `compressed-tensors`, `nvfp4-pack-quantized`; 62 shards safetensors; 95,9 GiB (103.022.994.376 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `zai-org/GLM-5.3-Flash` y conserva su arquitectura híbrida: 45 capas de decodificador, con 34 capas de atención lineal KDA y 11 capas MLA con atención dispersa DSA, más una torre de visión de 24 bloques que lo habilita para tareas image-text-to-text. Las capas 0 a 2 usan MLP denso y las capas 3 a 44 son MoE. Sobre esa base se aplicó una poda REAP de primer pase que reduce el número de expertos enrutados de 288 a 144 en cada capa MoE, manteniendo sin cambios el routing top-8 y el experto compartido.

La cuantización de esta build v1 es NVFP4 solo de pesos para expertos enrutados y compartidos, con escalas de grupo en FP8 E4M3 y escala global en F32; el resto de componentes permanece en BF16. La build se generó a partir del maestro FP8 v1 antes de que se corrigiera la ganancia de healing de ese maestro, de ahí el defecto de escalado en la ruta MoE. No se incluye el bloque MTP: no hay tensores de la capa 45 y `num_nextn_predict_layers` es 0. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato multi-turno (etiqueta `conversational`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`) gracias a la torre de visión de 24 bloques heredada del modelo base.
- Razonamiento y generación de código: el autor reporta que la build v2 del mismo modelo conserva el 94,8 % de la puntuación HumanEval+ del modelo sin podar.
- Contexto muy largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones con historial amplio.
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.
- No se documenta modo de razonamiento explícito ni capacidades de audio.
- El modelo no ha sido cargado en ningún runtime y el repositorio carece de `preprocessor_config.json` y `processor_config.json`, por lo que la pipeline multimodal no está operativa tal cual.

## Casos de uso

- Estudio de compresión de modelos MoE: sirve como referencia para investigar el impacto de la poda REAP al 50 % sobre el routing top-8 y el experto compartido, comparando la fidelidad de la ruta MoE frente al modelo sin podar.
- Análisis de cuantización NVFP4: útil para evaluar la combinación de `compressed-tensors` con `nvfp4-pack-quantized` en modelos de más de 160 B de parámetros, midiendo la degradación introducida por escalas de grupo de 16 elementos.
- Investigación de atención híbrida: el modelo permite estudiar el comportamiento conjunto de capas KDA de atención lineal y capas MLA con atención dispersa DSA en contextos de hasta 1 M de tokens.
- Reproducción de defectos de calibración: el fallo documentado de ganancia de primer momento (0,69 frente a 0,9111) lo convierte en un caso práctico para validar metodologías de medición de escalas en rutas MoE.
- Referencia para despliegue en dispositivos de 128 GB: el autor indica que la build v2, de 98,2 GiB, está pensada para dispositivos de 128 GB y se ha servido en Jetson AGX Thor; la v1 no se ha servido en ningún runtime.
- Punto de partida para conversiones a otros formatos: el repositorio hermano GGUF y las recetas de portabilidad a DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD e Intel Arc documentan el proceso de adaptación de estos pesos.
- No se recomienda su uso en producción, atención al cliente ni generación de código en pipelines reales: el autor marca explícitamente esta build como obsoleta y con un defecto conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre esta build v1 en la información disponible. El autor indica que la v1 no ha sido evaluada ni servida. Como referencia del mismo modelo podado, la build v2 conserva el 94,8 % de la puntuación HumanEval+ del modelo sin podar, con una concordancia top-1 de 0,839 frente al modelo sin podar, pero falla al completar entre el 44 % y el 72 % de las indicaciones de conocimiento general e instrucciones en generación emparejada.

| Metrica | v1 NVFP4 (este repo) | v2 NVFP4 | v1 FP8 |
|---|---|---|---|
| Top-1 vs sin podar | No evaluado | 0,8386 | 0,8370 |
| HumanEval+ retenido | No evaluado | 94,8 % | No disponible |
| Tasa de finalización en prompts generales | No evaluado | Falla en 44-72 % | No disponible |
| Tamano en disco | 95,9 GiB | 98,2 GiB | 157,0 GiB |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 95,9 GiB en disco (103.022.994.376 bytes en 62 shards safetensors), por lo que la inferencia requiere al menos ese espacio más la caché KV y buffers de activación; no se publica una estimación de VRAM de inferencia.
- El autor orienta la build v2, de tamaño equivalente, a dispositivos de 128 GB, y confirma que se ha servido en Jetson AGX Thor.
- No cabe en GPUs de consumo de 24 GB ni en configuraciones de 48 GB sin offloading; no se documenta ningún despliegue en RTX 4090 o similar.
- El repositorio de portabilidad del autor incluye recetas investigadas, no probadas, para DGX Spark, RTX 50/40/30, configuraciones multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- Opciones de despliegue: el servidor CUDA del autor para Thor solo admite los pesos NVFP4 v2; para llama.cpp existen builds GGUF del repositorio `GLM-5.3-Flash-REAP50-GGUF`, generadas a partir de los pesos FP8 v2. No se documenta soporte de vLLM, TGI ni Ollama para esta build.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Licencia | Estado |
|---|---|---|---|---|---|
| GLM-5.3-Flash-REAP50-NVFP4 (este repo) | 161,7 B tras poda (base 321,3 B) | 1.048.576 | NVFP4, `compressed-tensors` | MIT | Obsoleto, defecto conocido, no evaluado |
| GLM-5.3-Flash-REAP50-NVFP4-v2 | 161,7 B tras poda | 1.048.576 | NVFP4, `compressed-tensors` | MIT | Recomendado para dispositivos de 128 GB, top-1 0,8386 |
| GLM-5.3-Flash-REAP50-FP8-v2 | 161,7 B tras poda | 1.048.576 | FP8 | MIT | Maestro recomendado, top-1 0,8425, 160,6 GiB |
| GLM-5.3-Flash-REAP50-GGUF | 161,7 B tras poda | 1.048.576 | GGUF (desde FP8 v2) | MIT | Para llama.cpp |
| zai-org/GLM-5.3-Flash (base sin podar) | 321,3 B | 1.048.576 | FP8, 305,8 GiB | MIT | Referencia sin podar |

## Limitaciones y advertencias

- Defecto de escalado conocido: cada experto retenido está escalado por una ganancia de primer momento con mediana 0,69 frente al valor medido de 0,9111, lo que deja la ruta MoE aproximadamente 0,76× demasiado pequeña en relación con la atención, los expertos compartidos y el residual, en las 42 capas MoE. El maestro FP8 se corrigió el 2026-08-28, pero esta build nunca se corrigió.
- El autor la marca explícitamente como obsoleta y pide no usarla; la sustituye `GLM-5.3-Flash-REAP50-NVFP4-v2`.
- No ha sido cargada en ningún runtime ni evaluada con benchmarks de generación.
- No incluye el bloque MTP (sin tensores de la capa 45, `num_nextn_predict_layers` a 0).
- Faltan `preprocessor_config.json` y `processor_config.json`, por lo que la pipeline image-text-to-text no funciona tal cual.
- La poda REAP al 50 % degrada la calidad: la build v2 equivalente falla al completar entre el 44 % y el 72 % de las indicaciones de conocimiento general e instrucciones, por lo que el uso debe restringirse a tareas de código o experimentación controlada.
- Riesgo de alucinación no cuantificado en esta build; no hay evaluación disponible.
- No se declara lista de idiomas soportados, por lo que no se puede garantizar cobertura multilingüe.
- Licencia MIT heredada del modelo base: permite uso comercial, pero el estado defectuoso de los pesos hace desaconsejable cualquier despliegue en producción.
- El recuento de parámetros del Hub para este repositorio cuenta bytes empaquetados, no pesos; el dato de 161,7 B proviene del maestro FP8 v1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4
- Versión recomendada v2 NVFP4: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4-v2
- Maestro FP8 v2: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8-v2
- Builds GGUF: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Recetas de portabilidad y contrato de verificación: https://github.com/patrickbdevaney/glm-5.3-reap/tree/main/PORTING
- Paper referenciado en los tags: arxiv:2510.13999
