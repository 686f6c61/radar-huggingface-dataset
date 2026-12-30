# NeuralNotwerk/d1-Omni-2B-Glint-d1q

## Resumen

d1-Omni-2B-Glint-d1q es una conversión cuantizada del modelo multimodal LiquidAI/d1-Omni-2B al formato propietario `d1q` del Glint Decision Server (gds), un servidor ligero desarrollado por NeuralNotwerk que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. El modelo está pensado exclusivamente para ejecutarse dentro de Glint, sobre hardware de matrices enteras de Intel, AMD y NVIDIA, o en CPU.

El autor ha re-encodificado 142 matrices del modelo de lenguaje en códigos de 8 y 4 bits (enteros o coma flotante reducida), mientras que las torres de visión y audio se mantienen como copias en bfloat16 de los tensores originales. El decodificador de voz y el codebook embedding del modelo original (65 tensores) no están incluidos, por lo que la salida de habla no está soportada. El modelo base tiene 2B parámetros y es de tipo Omni (texto, visión y audio).

Su relevancia radica en que ofrece variantes calibradas con distintos equilibrios de precisión y tamaño (desde 1,3 GB hasta 2,0 GB por fichero) validadas frente a float32 sobre 262 respuestas de referencia, lo que permite desplegar inferencia multimodal de 2B parámetros en tarjetas de consumo o servidores modestos con requisitos de fidelidad medidos. La licencia LFM Open License v1.0 restringe el uso comercial a entidades con menos de 10 millones de dólares de facturación anual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision + audio), modelo base LiquidAI/d1-Omni-2B |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (w8a8), int4, int4-all, NVFP4, NVFP4-FFN, MXFP4, MXFP4-FFN, FP8; vision y audio en bfloat16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (uso comercial solo para entidades con <10 M USD de ingresos anuales) |
| Formato de pesos | safetensors con extension `.d1q.safetensors` (consumible solo por Glint Decision Server) |

## Arquitectura y entrenamiento

El modelo es una conversión de LiquidAI/d1-Omni-2B, un modelo multimodal de 2B parámetros que combina un language model con torres de visión (379 MB en bfloat16) y de audio (231 MB en bfloat16), cada una con su proyector. La conversión afecta a 142 matrices del language model, que se re-codifican como códigos de 8 y 4 bits, enteros o coma flotante reducida; las torres de visión y audio no se cuantizan. El decodificador de voz y el codebook embedding del modelo original (65 tensores) se han eliminado.

Las variantes 4-bit (`int4`, `mxfp4`, `nvfp4`) mantienen todas las matrices de atención en 8 bits (int8 o FP8 según la familia) y reparten entre el 15% y el 39% del trabajo de multiplicación en 4 bits; las variantes `-ffn` llevan todas las matrices feed-forward a 4 bits, lo que representa el 77% del trabajo. El autor midió la fidelidad frente a float32 sobre 262 respuestas (139 en conjunto reservado) usando tarjetas Intel Arc Pro con SYCL, con límites declarados de 0,012 / 0,07 / 0,2 de distancia media / percentil 99 / máxima y un 2% de respuestas cambiadas.

## Capacidades

- Clasificación de texto y decisiones tipadas: el servidor Glint responde preguntas de tipo `noul`, `choice` y `score` sobre un estado dado.
- Procesamiento multimodal de imagen y vídeo mediante la torre de visión en bfloat16 (fichero `d1-omni-2b.vision.safetensors`).
- Procesamiento de audio mediante el encoder de audio en bfloat16 (fichero `d1-omni-2b.audio.safetensors`).
- Generación de salida de habla: no soportada (el decodificador de voz y el codebook embedding están excluidos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Ejecución exclusivamente dentro de Glint Decision Server (`gds`); no es cargable por vLLM, llama.cpp, Ollama, TGI ni transformers estándar.

## Casos de uso

- Clasificación de documentos con imágenes: el modelo recibe texto junto con la torre de visión y devuelve una decisión tipada (`choice` o `score`) sobre el estado presentado; encaja en pipelines donde la salida debe ser una etiqueta estructurada y no texto libre.
- Verificación de calidad en líneas de producción: usando las variantes `-ffn` (1,5 GB) para minimizar huella en tarjetas modestas, el servidor devuelve un score calibrado por unidad procesada.
- Moderación de contenido multimodal: la combinación de encoder de audio y torre de visión permite puntuar clips cortos o transcripciones con una salida numérica calibrada.
- Enrutamiento de tickets con audio: peticiones con audio entran por `d1-omni-2b.audio.safetensors` y el modelo asigna una categoría (`choice`) dentro del flujo del servidor de decisiones.
- Evaluación de estado en agentes ligeros: el formato `noul` permite emitir un valor booleano o numérico sobre un estado observado, útil como eslabón determinista en sistemas con razonamiento de varios pasos gestionado fuera del modelo.
- Despliegue en CPU: al soportar `gds` ejecución en CPU, las variantes `int4-all` (1,3 GB) permiten servir las decisiones en máquinas sin GPU cuando la latencia no es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica mediciones de fidelidad frente a float32 obtenidas con SYCL sobre Intel Arc Pro:

| Variante | Trabajo en 4 bits | Distancia media / p99 / máxima (todas, 262) | Cambios (todas) | Distancia media / p99 / máxima (reservado, 139) | Cambios (reservado) |
|---|---|---|---|---|---|
| w8a8 | 0% | 0,0059 / 0,033 / 0,045 | 1 (0,4%) | 0,0056 / 0,027 / 0,045 | 1 (0,7%) |
| int4 | 23% | 0,0098 / 0,046 / 0,068 | 4 (1,5%) | 0,0096 / 0,046 / 0,051 | 2 (1,4%) |
| int4-all | 77% | 0,0476 / 0,214 / 0,286 | 11 (4,2%) | 0,0509 / 0,225 / 0,286 | 5 (3,6%) |
| fp8 | 0% | 0,0160 / 0,087 / 0,102 | 5 (1,9%) | 0,0170 / 0,087 / 0,096 | 2 (1,4%) |
| mxfp4 | 39% | 0,0171 / 0,103 / 0,173 | 5 (1,9%) | 0,0171 / 0,103 / 0,110 | 2 (1,4%) |
| mxfp4-ffn | 77% | 0,0244 / 0,137 / 0,149 | 8 (3,1%) | 0,0229 / 0,134 / 0,137 | 3 (2,2%) |
| nvfp4 | 15% | 0,0175 / 0,086 / 0,094 | 4 (1,5%) | 0,0179 / 0,084 / 0,094 | 2 (1,4%) |

El autor recomienda w8a8 como variante de referencia (2,0 GB), por debajo de sus límites declarados (0,012 / 0,07 / 0,2 y 2% de cambios). `int4` y `nvfp4` quedan dentro de esos límites; `int4-all` y `mxfp4-ffn` (77% en 4 bits) los superan en la métrica de distancia.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 1,3 GB (`int4-all`) a 2,0 GB (`w8a8` o `fp8`) para el fichero principal; añadir 379 MB si se usa visión y 231 MB si se usa audio.
- GPU recomendadas: el autor ha validado sobre tarjetas Intel Arc Pro con SYCL; también se soportan GPU AMD y NVIDIA con matrix engines enteros y CPU. No se han publicado modelos concretos probados más allá de Arc Pro.
- Cabe en GPU de consumo: los ficheros de 1,3–2,0 GB caben con holgura en cualquier GPU de consumo con 4 GB o más de VRAM, siempre que exista un backend de Glint compatible.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-Omni-2B-Glint-d1q | 2B | no disponible | Fidelidad int8: 0,0059 media frente a float32 (autor) | LFM Open License v1.0 (límite <10 M USD) | Hugging Face, solo para Glint |
| LiquidAI/d1-Omni-2B (original) | 2B | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |
| LiquidAI d1-2B (no omni) | 2B | no disponible | no disponible; la card del original indica que es más fuerte en texto y mejor calibrado | LFM Open License v1.0 | Hugging Face |
| Modelos de clasificación texto 2B estándar | 1–3B | no disponible | no disponible | variable | Hugging Face |

No se han publicado otros modelos comparables con resultados de benchmarks en la información disponible.

## Limitaciones y advertencias

- Licencia: LFM Open License v1.0; el uso comercial solo se concede a entidades con menos de 10 millones de dólares de ingresos anuales.
- Dependencia de plataforma: los ficheros `.d1q.safetensors` solo se cargan en Glint Decision Server; no hay interoperabilidad con herramientas habituales de inferencia.
- Sin salida de habla: el decodificador de voz y el codebook embedding (65 tensores) no están incluidos.
- Sin soporte de tool calling ni agentes multi-paso: el modelo devuelve decisiones tipadas, no texto libre.
- Sesgos y alucinaciones: no evaluados en la información disponible; la métrica publicada mide fidelidad frente a float32 del propio modelo, no exactitud de la tarea.
- Calibración de cuantización: `int4-all` y `mxfp4-ffn` (77% en 4 bits) superan los límites de distancia declarados por el autor; no se recomiendan si se exige fidelidad inferior a 0,012 de distancia media.
- Contexto e idiomas: longitud de contexto e idiomas soportados no disponibles.
- Las mediciones se hicieron sobre Intel Arc Pro con SYCL; el rendimiento puede variar en otros backends.
- El paquete de audio y visión no se cuantiza; el consumo de memoria total debe contemplar esos ficheros si se usan.

## Enlaces

- Repositorio del modelo: https://huggingface.co/NeuralNotwerk/d1-Omni-2B-Glint-d1q
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Servidor de decisiones: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Receta de conversión: fichero `RECIPE.md` en el repositorio del modelo
- Licencia: fichero `LICENSE` (LFM Open License v1.0) en el repositorio del modelo
