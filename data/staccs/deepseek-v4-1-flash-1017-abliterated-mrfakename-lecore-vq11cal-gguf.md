# staccs/DeepSeek-V4.1-Flash-1017-abliterated-mrfakename-lecore-vq11cal-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF de un solo archivo del modelo `mrfakename/DeepSeek-V4.1-Flash-1017-abliterated`, que a su vez es una version "abliterated" (con los mecanismos de rechazo atenuados) del `deepseek-ai/DeepSeek-V4.1-Flash-1017` de DeepSeek. El autor de la cuantizacion es el usuario de Hugging Face `staccs`, que la publica bajo el paraguas de un conjunto de herramientas propio denominado QwenCoin/TensorFold. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 106.804.403.562 parametros totales (unos 106,8 mil millones) y 557 mil millones de parametros en los expertos enrutados segun la model card, lo que sugiere una arquitectura MoE de gran escala con un esqueleto denso reducido.

El problema que resuelve esta publicacion es el de permitir ejecutar un modelo de ese tamano en hardware de gama alta para consumidores o estaciones de trabajo con memoria unificada, mediante una cuantizacion de vectores calibrada de 11 bits aplicada a los expertos enrutados y un esqueleto denso en q4_K. El resultado es un archivo de pesos de 103,43 GB (96,3 GiB) que, segun la model card, solo cabe en configuraciones de 128 GB como el Strix Halo de AMD, y que requiere un runtime especifico (`ds4-server`) y archivos auxiliares (torre de vision, borrador especulativo DSpark y tablas Engram de DeepSeek de unos 203 GB) para funcionar.

Es relevante ahora porque ilustra una tendencia de cuantizacion agresiva de modelos MoE de gran tamano para hardware no-datacenter, pero tambien porque su ecosistema es muy cerrado: no funciona con llama.cpp estandar, los loaders para ROCm/MLX/MPS estan en PRs abiertos y, segun la propia model card, todavia no se ha generado ningun token desde ningun checkpoint con esos loaders. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con esqueleto denso, atencion lineal en capas seleccionadas y tablas Engram de n-gramas |
| Parametros totales | 106.804.403.562 (unos 106,8 mil millones) |
| Parametros activos | no disponible (la model card menciona 557B en expertos enrutados, sin detallar activos por token) |
| Longitud de contexto | no disponible de forma explicita; la evaluacion usa ventanas de 2k y 16k tokens y la estimacion de KV se hace a 8.192 tokens |
| Tipos de cuantizacion | lecore VQ de 11 bits (codebooks de 2048 entradas) en expertos enrutados y compartidos; q4_K en esqueleto denso, embeddings y cabeza de salida; fp8 en `engram_wkv` |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico archivo de 103,43 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con un esqueleto denso que incluye las proyecciones de atencion (`q_a`, `q_b`, `kv`, `output_a`, `output_b`), las FFN de expertos compartidos (`shexp`), el indexador `attn_q_b` en capas con gating, la proyeccion `MTP main_proj` y la cabeza de salida. Segun la model card, el modelo incorpora atencion lineal en alguna forma (la estimacion de memoria KV excluye explicitamente el "linear-attention state"), ademas de tablas Engram de n-gramas que se usan sin modificar desde los shards originales de DeepSeek. Los expertos enrutados suman 557 mil millones de parametros, lo que confirma un diseno MoE de gran escala.

El entrenamiento original corresponde a DeepSeek; esta publicacion solo recuantiza. La cuantizacion de los expertos enrutados usa k-means ponderado por activacion (calibrado) sobre 65.536 tokens de calibracion, con codebooks de 11 bits y 2048 entradas, alcanzando 1,39 bits por peso y un coseno ponderado de 0,909. Los expertos compartidos usan lecore VQ11 con coseno 0,910. El esqueleto denso, los embeddings y la cabeza de salida se emiten en q4_K para aprovechar la ruta GEMV soportada por AMD. La model card indica que se paso una comprobacion de paridad de decodificacion contra los pesos fuente y un escaneo de tipos de archivo. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo DeepSeek-V4.1-Flash-1017 subyacente.
- Capacidad de vision: la model card incluye una torre de vision separada (`DeepSeek-V4.1-Flash.vision.gguf`, 0,90 GiB) que se carga con `--vision-gguf`, lo que indica soporte de entrada de imagenes.
- Decodificacion especulativa mediante el borrador DSpark (`dspark.llama.gguf`, 5,05 MiB), que acelera la generacion aceptando tokens propuestos por un modelo pequeno.
- Uso de tablas Engram de n-gramas para mejorar la prediccion, cargadas aparte mediante `--engram-dir`.
- Modo "abliterated": se han atenuado los mecanismos de rechazo, de modo que el modelo es mas permisivo con contenido que el modelo original rechazaria.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: la model card declara unicamente ingles (`language: en`).
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con modelos MoE de gran escala en estaciones de trabajo con memoria unificada: el modelo cabe en un Strix Halo de 128 GB (96,95 GiB totales con KV a 8.192 tokens), lo que permite investigar el comportamiento de un MoE de 106,8 mil millones de parametros sin acceso a un cluster de GPUs.
- Investigacion sobre cuantizacion de vectores: el repositorio documenta metricas de paridad (perplejidad, KL, acuerdo top-1, Jaccard top-p) frente al modelo fuente, lo que lo convierte en un caso de estudio util para evaluar tecnicas de VQ calibrada en expertos enrutados.
- Evaluacion de modelos "abliterated" y de sus implicaciones de seguridad: permite comparar el comportamiento del modelo con y sin atenuacion de rechazos en tareas de red teaming controlado.
- Procesamiento de imagenes con el modelo de lenguaje: la torre de vision permite alimentar imagenes junto con texto para tareas de descripcion o respuesta a preguntas visuales, siempre que se cargue el sidecar correspondiente.
- Generacion de texto asistida por decodificacion especulativa: el borrador DSpark permite medir el impacto de la decodificacion especulativa en latencia y tasa de aceptacion sobre un MoE cuantizado.
- Desarrollo y pruebas del runtime `ds4-server`: el modelo sirve como carga de trabajo de referencia para validar el servidor `staccs/ds4-winhip` y las rutas de carga de esqueleto denso, vision y Engram.
- Reproduccion de evaluaciones de cuantizacion: los datos de perplejidad y KL a 2k y 16k tokens permiten replicar el analisis de degradacion de la cuantizacion frente al modelo fuente.

## Benchmarks y rendimiento

La model card publica metricas de paridad de cuantizacion frente al modelo fuente (profesor = `mrfakename/DeepSeek-V4.1-Flash-1017-abliterated`), sobre el conjunto de test de WikiText-2:

| Metrica | Contexto 2k | Contexto 16k |
|---|---:|---:|
| Perplejidad | 2,799 | 2,917 |
| KL media vs fuente | 0,600 | 0,597 |
| KL mediana vs fuente | 0,044 | 0,091 |
| Acuerdo top-1 con fuente | 80,3% | 78,5% |
| Masa "junk" en ids reservados (media) | 1,77e-07 | 2,51e-07 |
| Masa "junk" en ids reservados (max) | 7,12e-05 | 9,56e-05 |
| Masa de escape fuera del top-50 fuente | 0,0345 | 0,0323 |
| Jaccard del conjunto top-p 0,95 vs fuente | 0,682 | 0,600 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 96,32 GiB; con KV en fp16 a 8.192 tokens se estiman 96,95 GiB totales (sin contar el estado de atencion lineal).
- No cabe en GPUs de 24 GB ni de 36 GB segun la tabla de la model card.
- Cabe en un Strix Halo de 128 GB (AMD, memoria unificada, pool HIP medido de 107,87 GiB).
- Requiere ademas unos 203 GB de shards Engram de DeepSeek (dos archivos de 101,5 GB cada uno), la torre de vision (0,90 GiB), el borrador DSpark (5,05 MiB) y el GGUF de esqueleto denso (605,8 MiB).
- Opciones de despliegue: unicamente `ds4-server` (`staccs/ds4-winhip`). No funciona con llama.cpp estandar. Los loaders de TensorFold para ROCm, MLX y MPS estan en PRs abiertos y, segun la model card, todavia no han generado ningun token.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (lecore-vq11cal GGUF) | 106,8 mil millones totales; 557B en expertos enrutados | no disponible (evaluado a 2k y 16k) | MIT | GGUF, solo `ds4-server` | Publicado, con sidecars y Engram externos |
| `mrfakename/DeepSeek-V4.1-Flash-1017-abliterated` (fuente) | 106,8 mil millones totales | no disponible | MIT (heredada) | safetensors | Publicado |
| `deepseek-ai/DeepSeek-V4.1-Flash-1017` (base original) | 106,8 mil millones totales | no disponible | MIT (heredada) | safetensors | Publicado |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta "abliterated": se han atenuado los mecanismos de rechazo, por lo que puede generar contenido que el modelo original rechazaria. No es adecuado para produccion sin filtros adicionales.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion agresiva (1,39 bits por peso en expertos) introduce ademas una divergencia medible frente al fuente (acuerdo top-1 del 80,3% a 2k y 78,5% a 16k, KL mediana de 0,044 a 0,091).
- El runtime es cerrado: solo funciona con `ds4-server`; no es compatible con llama.cpp estandar, vLLM, TGI ni Ollama. Los loaders para ROCm, MLX y MPS no han generado ningun token segun la propia model card.
- Requiere descargar aparte unos 203 GB de tablas Engram de DeepSeek, ademas de los sidecars de vision, DSpark y esqueleto denso, lo que eleva el espacio en disco muy por encima de los 103 GB del archivo principal.
- El borrador DSpark esta entrenado sobre los pesos de la variante pqhaz; con otras abliteraciones la tasa de aceptacion sera menor.
- La licencia MIT se hereda del modelo base, pero el uso comercial debe verificarse contra los terminos del modelo DeepSeek original y de la abliteracion de mrfakename.
- El repositorio tiene 0 likes y 9.420 descargas, con actualizacion en diciembre de 2026; el ecosistema QwenCoin/TensorFold es experimental y esta en desarrollo activo.
- La model card indica que el modo "circuits" esta pendiente de "bake" y que existe un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que puede indicar un empaquetado incompleto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-mrfakename-lecore-vq11cal-GGUF
- Modelo base (abliteracion de mrfakename): https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1017-abliterated
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Sidecars (vision, DSpark, esqueleto denso): https://huggingface.co/staccs/ds41-sidecars
- Runtime ds4-server: https://huggingface.co/staccs/ds4-winhip
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
