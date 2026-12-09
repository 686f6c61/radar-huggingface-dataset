# staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF es una cuantizacion GGUF de un solo archivo del modelo pqhaz/DeepSeek-V4.1-Flash-1017-heretic, que a su vez es una version "abliterated" (sin mecanismos de rechazo) del DeepSeek-V4.1-Flash-1017 de DeepSeek. El modelo lo publica el usuario staccs dentro de la flota QwenCoin, usando su motor TensorFold y una tecnica propia de cuantizacion vectorial de 11 bits calibrada por activaciones (lecore-vq11cal) aplicada a los expertos enrutados de la arquitectura MoE.

El modelo base declara 106.804.403.562 parametros totales, con una arquitectura MoE que combina atencion lineal y una estructura de "Engram" con tablas n-gram externas de aproximadamente 203 GB. El resultado es un GGUF de 103,43 GB (96,3 GiB) que solo puede ejecutarse en configuraciones de gran memoria, como un equipo Strix Halo de 128 GB, y unicamente mediante el servidor propietario ds4-server del autor, no con llama.cpp estandar.

La relevancia de esta ficha radica en que documenta un caso extremo de cuantizacion agresiva (1,39 bits por peso en los expertos enrutados) sobre un modelo de mas de 100.000 millones de parametros, con metricas de paridad frente al modelo fuente. Es un artefacto experimental orientado a entornos de investigacion con hardware especifico, no a produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion lineal (segun model card; detalles completos no disponibles) |
| Parametros totales | 106.804.403.562 (106,8 B) |
| Parametros activos | no disponible (la model card menciona 557B en expertos enrutados, dato inconsistente con el total) |
| Longitud de contexto | 16k verificado en evaluacion; contexto maximo no disponible |
| Tipos de cuantizacion | lecore-vq11cal (VQ 11 bits, 2048 entradas de codebook) en expertos enrutados; lecore VQ11 en expertos compartidos; q4_K en esqueleto denso, embeddings y cabeza de salida; fp8 en engram_wkv |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico archivo de 103,43 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-V4.1-Flash-1017 original: un transformer con mezcla de expertos (MoE) que incorpora atencion lineal y un componente denominado Engram, consistente en tablas n-gram externas que se cargan por separado (dos shards de 101,5 GB cada uno, aproximadamente 203 GB en total). Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base.

La innovacion principal de este repositorio es la cuantizacion. Los expertos enrutados se comprimen mediante cuantizacion vectorial de 11 bits con codebooks de 2048 entradas, calibrada por activaciones con k-means ponderado sobre 65.536 tokens de calibracion, alcanzando 1,39 bits por peso y un coseno ponderado de 0,909. El esqueleto denso (proyecciones de atencion, FFN de expertos compartidos, indexer, MTP y cabeza de salida) se emite en q4_K, los embeddings en q4_K y engram_wkv en fp8. El autor declara que la comprobacion de paridad de decodificacion frente a los pesos fuente ha pasado. Ademas, el modelo incorpora un borrador especulativo DSpark (5,05 MiB) para decodificacion especulativa y una torre de vision separada (0,90 GiB).

## Capacidades

- Generacion de texto en ingles, con modo de razonamiento segun el modelo base (no detallado en la informacion disponible).
- Procesamiento de imagenes mediante la torre de vision externa DeepSeek-V4.1-Flash.vision.gguf.
- Decodificacion especulativa mediante el borrador DSpark, que acelera la generacion cuando se usa con el servidor ds4-server.
- Comportamiento "abliterated": el autor reporta 0 rechazos en 15 pruebas, es decir, el modelo no aplica negativas de seguridad del modelo original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Uso de tablas Engram n-gram para recuperacion de patrones de contexto largo.

## Casos de uso

- Investigacion sobre cuantizacion extrema: el modelo sirve para estudiar el impacto de la cuantizacion vectorial de 11 bits en un MoE de 106,8 B, comparando perplexity, KL y acuerdo top-1 frente al modelo fuente en distintos contextos.
- Evaluacion de paridad de pesos: util para validar tecnicas de calibracion por activaciones y medir la masa de probabilidad "basura" en tokens reservados, con metricas ya publicadas por el autor.
- Experimentacion con decodificacion especulativa: el borrador DSpark permite medir tasas de aceptacion y ganancias de latencia en hardware con memoria unificada grande.
- Procesamiento de imagenes en ingles: con la torre de vision externa, puede emplearse para tareas de descripcion o analisis de imagenes en entornos de investigacion sin restricciones de contenido.
- Estudio de modelos sin alineacion de seguridad: como modelo abliterated, es util para investigar comportamientos de modelos sin mecanismos de rechazo, siempre en entornos controlados.
- Pruebas de despliegue en hardware no convencional: sirve para validar el servidor ds4-server y el motor TensorFold en equipos Strix Halo de 128 GB, un nicho de memoria unificada frente a GPUs discretas.
- Analisis de recuperacion con Engram: permite experimentar con las tablas n-gram del modelo original para tareas de contexto largo, aunque requiere descargar 203 GB adicionales.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente al modelo fuente sin cuantizar (WikiText-2, conjunto de test), con el esqueleto q4_K actual y la emision anterior con esqueleto fp8:

| Metrica | 2k contexto | 16k contexto |
|---|---:|---:|
| Perplexity (build q4_K) | 2,78 | 2,98 |
| Top-1 agreement (build q4_K) | 0,804 | 0,781 |
| Rechazos (build q4_K) | 0/15 | no aplica |
| Perplexity (build fp8 anterior) | 2,762 | 2,902 |
| KL medio vs fuente | 0,591 | 0,588 |
| KL mediano vs fuente | 0,042 | 0,089 |
| Acuerdo top-1 con fuente | 80,9% | 79,0% |
| Masa basura en ids reservados (media) | 1,51e-07 | 2,43e-07 |
| Masa basura en ids reservados (max) | 5,58e-05 | 9,95e-05 |
| Masa de escape fuera del top-50 fuente | 0,0341 | 0,0314 |
| Jaccard top-p 0,95 vs fuente | 0,688 | 0,625 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 96,95 GiB en total para los pesos lecore-vq11cal (96,32 GiB de pesos mas 0,62 GiB de KV en fp16 a 8.192 tokens), sin contar el estado de atencion lineal ni los shards Engram.
- Memoria adicional: aproximadamente 203 GB para las tablas Engram, mas 0,90 GiB de torre de vision y 5,05 MiB de borrador DSpark.
- GPU compatibles: segun la tabla del autor, no cabe en GPUs de 24 GB ni de 36 GB; si cabe en un Strix Halo de 128 GB (pool HIP medido de 107,87 GiB).
- Cabe en GPU consumer: no en RTX 4090 (24 GB) ni en GPUs de 36 GB; solo en configuraciones de memoria unificada de 128 GB como Strix Halo.
- Opciones de despliegue: exclusivamente ds4-server (staccs/ds4-winhip); no compatible con llama.cpp estandar. Los loaders para TensorFold (ROCm, MLX, MPS) estan en pull requests abiertos y aun no han generado tokens desde ningun checkpoint.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (staccs, lecore-vq11cal) | 106,8 B | 16k verificado | VQ 11 bits + q4_K | MIT | GGUF, solo ds4-server |
| pqhaz/DeepSeek-V4.1-Flash-1017-heretic (fuente) | 106,8 B | no disponible | sin cuantizar | no disponible | pesos completos |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (original) | no disponible | no disponible | sin cuantizar | no disponible | pesos oficiales |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- El modelo solo se ejecuta con el servidor ds4-server del autor; no funciona con llama.cpp estandar ni con las herramientas habituales de inferencia GGUF.
- Requiere descargar aproximadamente 203 GB adicionales de tablas Engram del repositorio oficial de DeepSeek, lo que eleva el espacio total muy por encima de los 103 GB del archivo principal.
- La cuantizacion es extremadamente agresiva (1,39 bits por peso en expertos enrutados), con un acuerdo top-1 del 80,9% frente al modelo fuente y una Jaccard top-p de 0,688; esto implica divergencias medibles en la distribucion de salida.
- El modelo es "abliterated": no aplica rechazos de seguridad, lo que lo hace inadecuado para aplicaciones de cara al publico sin moderacion externa.
- Solo declara soporte de ingles; no hay evidencia de capacidades multilingues.
- El contexto maximo no esta documentado; la evaluacion solo cubre hasta 16k tokens.
- La model card indica un dato inconsistente: menciona 557B de parametros en expertos enrutados frente a 106,8 B totales declarados en safetensors.
- El estado "circuits mode" figura como pendiente de "bake" y no hay manifiesto qwencoin-circuits.json que cubra el archivo model-qwencoin-circuits.safetensors incluido.
- La licencia MIT se aplica a este repositorio de cuantizacion, pero la licencia del modelo base y del modelo original de DeepSeek no se detalla en la informacion disponible; conviene verificar antes de un uso comercial.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada, aunque es esperable en modelos sin alineacion de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF
- Modelo base (abliterated): https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Sidecars (vision, DSpark, esqueleto denso): https://huggingface.co/staccs/ds41-sidecars
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull requests de loaders TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Servidor ds4-server: https://huggingface.co/staccs/ds4-winhip
