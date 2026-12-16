# Xylolabs/Qwen3.6-35B-A3B-MLX-6bit

## Resumen

Qwen3.6-35B-A3B-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen3.6-35B-A3B, publicada por Xylolabs. Se trata de un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para generacion de texto y cargas conversacionales en hardware Apple Silicon.

La cuantizacion emplea una calibracion combinada de OBS, GPTQ y reconstruccion por bloques con `group_size=64`, logrando 6,65 bits efectivos por peso y un tamano de 28,795 GB. El codificador de vision y la cabeza MTP del modelo original se han omitido, por lo que esta variante es exclusivamente de texto. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Su relevancia radica en que permite ejecutar un MoE de 35B con ventana de contexto nativa de 262.144 tokens en equipos Apple con memoria unificada, manteniendo una fidelidad respecto al BF16 original de 97,17 % top-1 en WikiText-2 y 98,02 % en chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, 40 capas |
| Parametros totales | 35B (recuento sin verificar por el autor de la ficha) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX 6-bit (6,65 bits efectivos/peso, group_size=64); el autor publica tambien 8, 4 y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, 28,795 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea un diseno hibrido de 40 capas con layout `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE))`. La Gated DeltaNet usa atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128; la Gated Attention usa 16 cabezas Q y 2 KV con dimension 256 y RoPE de 64. El bloque MoE tiene 256 expertos con 8 enrutados y 1 compartido activados por token, con dimension intermedia de 512. La dimension oculta es 2048 y el vocabulario 248.320 (padded). El modelo fue entrenado con pre-entrenamiento y post-entrenamiento, e incluye una cabeza MTP entrenada en multiples pasos.

La cuantizacion de Xylolabs aplica 8 bits afin (g64) a `embed_tokens` y `lm_head`, 6 bits afin (g64, OBS MoE en dos pasadas) a las capas de atencion lineal, atencion, experto compartido y `switch_mlp` enrutado, y mantiene en bfloat16 las normas y las puertas del router MoE. Segun la model card, la calibracion se realizo con OBS, GPTQ y reconstruccion por bloques.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato causal.
- Razonamiento y codigo, con mejoras especificas en "agentic coding": flujos de frontend y razonamiento a nivel de repositorio.
- Preservacion de razonamiento ("thinking preservation"): opcion para retener contexto de razonamiento de mensajes historicos.
- Capacidades de agente y razonamiento multi-paso, segun la model card del modelo base.
- Ventana de contexto muy larga (262.144 tokens nativos), adecuada para documentos extensos y repositorios.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida en esta cuantizacion (el codificador de vision se omite).
- Etiquetas think: la model card menciona modo de razonamiento, sin detallar el formato exacto.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y refactorizar codigo con tool calling y contexto de hasta 262.144 tokens, suficiente para cargar un repositorio mediano en la ventana de contexto.
- Agente de desarrollo en pipelines de CI/CD: la preservacion de razonamiento entre turnos permite iterar sobre errores de compilacion o tests fallidos manteniendo el hilo de depuracion.
- Analisis de documentos largos en Apple Silicon: con 262.144 tokens nativos puede procesar informes, contratos o bases de codigo extensas sin chunking agresivo.
- Atencion al cliente automatizada: conversaciones multi-turno con memoria de contexto largo y coste de inferencia reducido gracias a solo 3B parametros activos por token.
- Generacion aumentada por recuperacion (RAG) local: el formato MLX y el tamano de 28,8 GB permiten desplegar el modelo en un Mac Studio o MacBook Pro con memoria unificada alta sin depender de la nube.
- Prototipado de agentes con razonamiento multi-paso: util para evaluar flujos de agentes que requieren planificacion y llamadas a herramientas antes de pasar a produccion.
- Investigacion sobre cuantizacion: la model card publica metricas KL y top-1 frente a BF16 para 8, 6, 4 y 3 bits, lo que permite estudiar el compromiso precision-memoria en MoE.

## Benchmarks y rendimiento

Datos publicados por Xylolabs para la cuantizacion MLX 6-bit frente a BF16, medidos en NVIDIA H200 con `mlx-lm`:

| Metrica | MLX 6-bit | MLX 8-bit | MLX 4-bit | MLX 3-bit |
|---|---:|---:|---:|---:|
| Tamano (GB) | 28,795 | 36,828 | 20,722 | 16,530 |
| WikiText-2 KL | 0,005390 | 0,004650 | 0,018223 | 0,049861 |
| WikiText-2 top-1 (%) | 97,17 | 97,48 | 94,53 | 90,91 |
| Chat KL | 0,005816 | 0,005061 | 0,019602 | 0,049752 |
| Chat top-1 (%) | 98,02 | 98,30 | 96,07 | 93,47 |
| Held-out KL | 0,008581 | 0,006632 | 0,033360 | 0,094646 |
| Held-out top-1 (%) | 96,85 | 97,31 | 94,16 | 90,19 |
| Answer check | 6/7 | 6/7 | 6/7 | 7/7 |

La model card del modelo base incluye una tabla comparativa de benchmarks de lenguaje frente a Qwen3.5-27B, Gemma4-31B, Qwen3.5-35BA3B y Gemma4-26BA4B, pero los valores numericos no estan presentes en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28,795 GB solo para pesos en 6 bits; con cache KV y overhead de ejecucion se recomienda al menos 36-40 GB de memoria unificada.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M2/M3/M4 Max y Ultra). La model card indica que las mediciones se realizaron en NVIDIA H200 con `mlx-lm`, pero el despliegue natural es en Mac.
- Cabe en consumer GPU: en Apple Silicon, si, en configuraciones con 36 GB o mas de memoria unificada. En GPU NVIDIA consumer (RTX 4090, 24 GB) no cabe en 6 bits; seria necesario bajar a 4 bits (20,7 GB) o 3 bits (16,5 GB).
- Opciones de despliegue: `mlx-lm` (libreria oficial del repo); el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, pero esta cuantizacion MLX concreta esta orientada a `mlx-lm`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-MLX-6bit (este) | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | MLX safetensors 6-bit, 28,8 GB | Hugging Face, 257 descargas |
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | Transformers BF16 | Hugging Face |
| Qwen3.5-35BA3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |
| Gemma4-26BA4B | 26B totales / 4B activos | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables citados en la model card del base (Qwen3.5-27B, Gemma4-31B, Qwen3.5-35BA3B, Gemma4-26BA4B) no tienen ficha detallada en la informacion proporcionada; sus parametros y contexto no estan disponibles.

## Limitaciones y advertencias

- La cuantizacion omite el codificador de vision y la cabeza MTP: no sirve para tareas multimodales ni para decodificacion especulativa con MTP.
- La cuantizacion a 6 bits introduce una degradacion medible frente a BF16 (KL 0,005390 en WikiText-2, top-1 97,17 %); para tareas sensibles a precision conviene validar con el 8-bit.
- El recuento de parametros de 35B no esta verificado por el autor de la ficha.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no se han publicado tasas especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene verificar el rendimiento en castellano antes de usarlo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- El modelo esta etiquetado como `text-generation` y `conversational`, pero no se detalla el formato de prompt recomendado.
- La cuantizacion MLX no es portable a GPU NVIDIA sin reconversion; para entornos CUDA habria que usar el modelo base o cuantizaciones GGUF/AWQ alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
