# Xylolabs/gemma-4-26B-A4B-it-NVFP4

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-NVFP4` es una cuantizacion en NVFP4 del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por Xylolabs. Se trata de un checkpoint de 16,423 GB en dos shards que mantiene el pipeline `image-text-to-text` del modelo base, por lo que conserva la capacidad de procesar imagenes y texto de forma conjunta.

La cuantizacion emplea el formato NVFP4 (`compressed-tensors`, `nvfp4-pack-quantized`, grupo 16 con FP4 E2M1) aplicado con OBS/GPTQ sobre las 30 capas del decoder. Los tensores de vision y multimodales, los pesos atados `embed_tokens`/`lm_head` y los routers permanecen en BF16, lo que preserva la ruta multimodal y el enrutado del modelo. El resultado es un checkpoint de aproximadamente 16,4 GB frente a los pesos BF16 del modelo base, con una perdida de fidelidad medida en KL y top-1 frente al BF16 original.

Su relevancia radica en que permite desplegar un modelo multimodal de 26B con pesos activos de 4B (segun la nomenclatura A4B del modelo base) en hardware con menos memoria que el checkpoint BF16, manteniendo una calidad cercana al original segun las metricas del autor. La licencia es Apache-2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), segun modelo base `gemma-4-26B-A4B-it`; detalles internos no disponibles |
| Parametros totales | 26B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 4B (segun nomenclatura A4B del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (compressed-tensors, nvfp4-pack-quantized, group-16 FP4 E2M1); vision/multimodal, embed_tokens/lm_head y routers en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2 shards, 16,423 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base `google/gemma-4-26B-A4B-it` (revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`). La cuantizacion se aplica sobre las 30 capas del decoder mediante OBS/GPTQ, usando el esquema NVFP4 de `compressed-tensors` con cuantizacion por grupos de 16 en formato FP4 E2M1. Los tensores de vision y multimodales, los pesos atados `embed_tokens`/`lm_head` y los routers del modelo se mantienen en BF16. El pipeline declarado es `image-text-to-text`, coherente con el modelo base multimodal.

No se dispone de informacion detallada sobre la arquitectura interna del modelo base (tipo exacto de atencion, composicion del dataset de entrenamiento, numero de tokens, uso de RLHF/DPO o innovaciones tecnicas especificas). La model card del checkpoint cuantizado no documenta estos extremos y remite a la model card del modelo base, cuyo contenido no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base instruct (`-it`).
- Procesamiento de imagen y texto (`image-text-to-text`): el checkpoint conserva los tensores de vision en BF16, por lo que mantiene la capacidad multimodal del modelo base.
- Conversacion multi-turno (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en produccion: el checkpoint permite desplegar un modelo image-text-to-text de 26B en 16,4 GB, lo que reduce los requisitos de memoria frente al BF16 y facilita servir conversaciones con imagenes en infraestructura de una sola GPU de gama alta.
- Analisis de documentos con imagenes: al conservar los tensores de vision en BF16, puede recibir capturas, escaneos o figuras junto con texto y responder preguntas sobre ellos en un pipeline `transformers` estandar.
- Atencion al cliente con soporte visual: integrado en un servicio conversacional, el modelo puede gestionar turnos sucesivos y adjuntos de imagen; la longitud de contexto concreta no esta documentada, por lo que el dimensionado debe validarse con el modelo base.
- Evaluacion de cuantizacion en investigacion: el checkpoint incluye metricas de fidelidad (KL y top-1 frente a BF16) y archivos `BENCHMARKS.md` y `accuracy-by-size.csv`, lo que lo hace util como referencia para estudiar el impacto de NVFP4 en modelos multimodales.
- Despliegue en entornos con restricciones de memoria: para equipos que no pueden cargar el checkpoint BF16 completo, esta variante de 16,4 GB ofrece una alternativa con perdida de fidelidad medida y documentada.
- Prototipado rapido con `transformers`: al estar en safetensors y declarar `library_name: transformers`, se puede cargar directamente en scripts de inferencia existentes sin cambiar el pipeline.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por el autor, medidas en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16) frente al modelo BF16:

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 16,423 GB | 0,655534 | 72,27% | 0,359575 | 84,17% | 0,771440 | 75,63% | 40/40 (0 lost) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con otros modelos. El autor remite a `BENCHMARKS.md` y `accuracy-by-size.csv` para resultados W4A4 completos y comparativas de baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 16,423 GB en disco; en memoria se requiere al menos esa cantidad mas el overhead de activaciones y KV cache, que no esta cuantificado en la informacion disponible.
- GPU recomendadas: la medicion del autor se realizo en NVIDIA H200; no se documentan otras GPU probadas.
- Compatibilidad con GPU de consumo: no disponible. El formato NVFP4 requiere soporte de hardware especifico, que no se detalla en la informacion proporcionada.
- Opciones de despliegue: `transformers` (libreria declarada) y `compressed-tensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-NVFP4 | 26B totales / 4B activos (sin verificar) | no disponible | NVFP4 (safetensors) | apache-2.0 | Cuantizacion multimodal con vision en BF16 |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (sin verificar) | no disponible | BF16 (safetensors) | apache-2.0 | Modelo base sin cuantizar |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | No se dispone de datos |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad frente al BF16: KL de 0,655534 en WikiText-2 y top-1 de 72,27%, con KL de 0,771440 y top-1 de 75,63% en held-out text.
- El recuento de parametros (26B totales, 4B activos) procede de la nomenclatura del modelo base y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El formato NVFP4 exige soporte de hardware y software especifico; la compatibilidad con GPU de consumo no esta documentada.
- No se documentan sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio y la licencia del modelo base.
- La cuantizacion se aplico sobre 30 capas del decoder; el comportamiento fuera de esa ruta (vision, routers, embeddings) depende de los tensores BF16 conservados.
- El modelo tiene 57 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
