# staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF es una cuantizacion GGUF del modelo abliterado dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8, que a su vez deriva del DeepSeek-V4.1-Flash-1017 de DeepSeek. El autor de esta ficha es staccs, que lo publica dentro de su flota QwenCoin usando el motor TensorFold. El modelo base es un transformer de tipo MoE (mezcla de expertos) con 106.804.403.562 parametros totales; de ellos, 557.000 millones corresponden a los expertos enrutados segun la model card, lo que indica que el conteo de safetensors corresponde al esqueleto denso mas los expertos cuantizados.

La relevancia de esta publicacion es doble. Por un lado, aplica una cuantizacion de vector quantization (VQ) de 11 bits calibrada por activacion sobre los expertos enrutados (1,39 bpw, coseno ponderado 0,909), lo que reduce un modelo de gran tamano a un unico archivo GGUF de 103,43 GB (96,3 GiB). Por otro, incorpora la abliteration de dealignai, que elimina los rechazos del modelo original, y anade soporte para vision, decodificacion especulativa DSpark y tablas Engram.

El contexto de uso es limitado: el modelo no funciona en llama.cpp estandar, sino en el servidor propietario ds4-server de staccs, y requiere sidecars adicionales (torre de vision, drafter especulativo, esqueleto denso y aproximadamente 203 GB de shards Engram) para servir el runtime completo. La licencia es MIT, pero las dependencias de ejecucion y los datos de evaluacion son escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal y mecanismo Engram; abliterado |
| Parametros totales | 106.804.403.562 |
| Parametros activos | no disponible (557B en expertos enrutados segun la model card) |
| Longitud de contexto | no disponible (evaluado a 2k y 16k en la model card) |
| Tipos de cuantizacion | lecore-vq11cal (VQ 11 bits, 2048 entradas de codebook, 1,39 bpw en expertos enrutados); q4_K en esqueleto denso, token embedding y capa de salida; fp8 en engram_wkv |
| Idiomas soportados | en (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico archivo de 103,43 GB / 96,3 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con atencion lineal en parte de las capas y un mecanismo Engram de tablas n-gram. El modelo original es DeepSeek-V4.1-Flash-1017; dealignai aplico la abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) para producir la variante UNCENSORED en FP8, y staccs re-cuantizo esa variante. La cuantizacion lecore-vq11cal usa k-means ponderado por activacion sobre 65.536 tokens de calibracion, con codebooks de 2048 entradas y 11 bits para los expertos enrutados (1,39 bits por peso, coseno ponderado 0,909) y VQ11 para los expertos compartidos (coseno 0,910). El esqueleto denso (atencion q_a/q_b/kv/output_a/output_b, FFN de expertos compartidos, indexer, MTP main_proj y cabeza de salida) se reemite en q4_K para la ruta GEMV soportada por AMD.

No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni si hubo RLHF o DPO. La model card menciona un "decode-parity check" contra los pesos fuente y una comprobacion de tipos de archivo superada, pero no aporta detalles sobre el proceso de entrenamiento original. La innovacion tecnica destacable de esta ficha es la propia cuantizacion VQ calibrada por activacion, junto con el uso de decodificacion especulativa DSpark y las tablas Engram de DeepSeek usadas sin modificar.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado en la model card).
- Razonamiento y respuesta sin rechazos gracias a la abliteration de dealignai.
- Procesamiento de imagenes mediante la torre de vision sidecar DeepSeek-V4.1-Flash.vision.gguf (0,90 GiB).
- Decodificacion especulativa con el drafter DSpark (5,05 MiB) para acelerar la generacion.
- Soporte de tablas Engram n-gram para recuperacion de contexto y conocimiento factual.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Generacion de texto sin restricciones de contenido: el modelo esta abliterado, por lo que puede producir respuestas que el modelo original rechazaria; util para investigacion sobre alineacion y estudios de sesgo.
- Procesamiento de imagenes con texto: la torre de vision sidecar permite entrada multimodal (imagen mas prompt) en tareas de descripcion o extraccion de informacion.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve para estudiar el impacto de VQ de 11 bits en un MoE de gran tamano, con metricas de perplejidad y KL frente al modelo fuente.
- Despliegue en hardware de gran memoria: con 96,95 GiB totales (pesos mas KV fp16 a 8.192 tokens), encaja en un sistema con 128 GB de memoria unificada como Strix Halo, lo que permite servir el modelo en una estacion de trabajo.
- Generacion acelerada con decodificacion especulativa: el drafter DSpark permite reducir la latencia en cargas de generacion larga, adecuado para prototipos de chat.
- Recuperacion factual mediante Engram: las tablas n-gram de DeepSeek permiten mejorar la coherencia en dominios con vocabulario especifico, util para asistentes tecnicos.
- Evaluacion comparativa de abliteraciones: al existir otras variantes abliteradas del mismo modelo base, este checkpoint sirve para comparar tasas de aceptacion del drafter y calidad de cuantizacion entre builds.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion frente al modelo fuente (teacher) sobre WikiText-2, con contexto de 2k y 16k:

| Metrica | 2k contexto | 16k contexto |
|---|---:|---:|
| Perplejidad | 2,817 | 2,936 |
| KL medio vs fuente | 0,587 | 0,584 |
| KL mediano vs fuente | 0,047 | 0,093 |
| Acuerdo top-1 con fuente | 80,2% | 78,6% |
| Masa basura en ids reservados (media) | 2,10e-07 | 2,44e-07 |
| Masa basura en ids reservados (max) | 7,66e-05 | 8,23e-05 |
| Masa de escape fuera del top-50 de la fuente | 0,0359 | 0,0316 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 96,95 GiB para pesos mas KV fp16 a 8.192 tokens (sin contar el estado de atencion lineal); el archivo de pesos solo ocupa 96,3 GiB.
- No cabe en GPU consumer de 24 GB ni de 36 GB (segun la tabla de compatibilidad de la model card).
- Cabe en un sistema con 128 GB de memoria unificada, como el Strix Halo (pool HIP medido de 107,87 GiB).
- Requiere aproximadamente 203 GB adicionales de shards Engram, mas los sidecars de vision (0,90 GiB), drafter (5,05 MiB) y esqueleto denso (605,8 MiB).
- Opciones de despliegue: exclusivamente ds4-server (staccs/ds4-winhip); no funciona en llama.cpp estandar. Los loaders para TensorFold (ROCm, MLX, MPS) estan en PRs abiertos y aun no han generado tokens desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (staccs) | 106,8B (557B en expertos) | no disponible | MIT | GGUF | ds4-server |
| dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 | no disponible | no disponible | no disponible | FP8 | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | safetensors | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta abliterado: elimina los rechazos de seguridad, lo que implica riesgo de generar contenido danino, ilegal o sesgado sin filtros.
- Riesgo de alucinacion: la perplejidad de 2,817 y el acuerdo top-1 del 80,2% frente a la fuente indican divergencia respecto al modelo original, que puede traducirse en errores factuales adicionales.
- Solo soporta ingles segun la model card; no se declaran otros idiomas.
- La licencia MIT cubre los pesos, pero el uso comercial requiere revisar las licencias del modelo base y de los sidecars.
- No funciona en llama.cpp estandar ni en GPUs consumer; el despliegue depende de un servidor propietario (ds4-server) y de aproximadamente 203 GB de shards Engram adicionales.
- Los loaders TensorFold para ROCm, MLX y MPS no estan terminados; no se ha generado ningun token desde esos backends.
- La evaluacion se limita a WikiText-2 con contexto de 2k y 16k; no hay benchmarks estandar ni datos de contexto maximo.
- El estado de atencion lineal no se cuenta en el calculo de memoria, por lo que el consumo real puede ser superior al estimado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF
- Modelo base (dealignai): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- Modelo original (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Sidecars (vision, drafter, esqueleto denso): https://huggingface.co/staccs/ds41-sidecars
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
