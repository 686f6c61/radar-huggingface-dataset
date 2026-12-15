# wimmmm/deepseek-v4.1-flash-1214-iq1s-radiance

## Resumen

`wimmmm/deepseek-v4.1-flash-1214-iq1s-radiance` es un contenedor de cuantizacion en formato Radiance (`.rad`) del checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario wimmmm. No es un modelo entrenado desde cero, sino una conversion a baja precision del modelo original: el tronco FP8 y los expertos MXFP4 se han recuantizado con la receta `deepseek41-ud-iq1s` de radiance, dejando los expertos enrutados en iq1_s (54 reglas) e iq2_xxs (26 reglas), la atencion en q6_K/q5_K/q8_0 y la tabla Engram en iq4_nl. El resultado es un unico fichero de 243,4 GiB.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de arquitectura MoE de gran tamano con 1.048.576 tokens de contexto nativo (YaRN x16 sobre 64k) en hardware de consumo profesional, concretamente 4x AMD Radeon AI PRO R9700 con tensor paralelo 4, usando el motor radiance 2.9.0. El modelo es solo texto (la vision se desactiva en la conversion) y el drafter DSpark no esta cuantizado, por lo que la decodificacion especulativa debe desactivarse (`num-speculative-tokens: 0`).

La model card no documenta parametros totales, licencia, idiomas ni datos de entrenamiento del modelo base; toda la informacion disponible se refiere al proceso de conversion y al despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tronco FP8 + expertos MXFP4 en el checkpoint original; recuantizado a iq1_s/iq2_xxs en esta version) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (YaRN x16 sobre 64k) |
| Tipos de cuantizacion | IQ1_S (expertos enrutados, 54 reglas), IQ2_XXS (26 reglas), Q6_K/Q5_K/Q8_0 (atencion), IQ4_NL (tabla Engram) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Radiance (`.rad`), 243,4 GiB |

## Arquitectura y entrenamiento

El modelo base `DeepSeek-V4.1-Flash-1214` es un transformer con mezcla de expertos (MoE) segun se deduce de la nomenclatura de la receta de cuantizacion (expertos enrutados, reglas por experto, tabla Engram). El checkpoint oficial se distribuye con tronco en FP8 y expertos en MXFP4. Esta version no ha sido reentrenada: es una conversion con `rad-convert` desde la imagen `docker.io/stilldeadcode/radiance:2.9.0` (image id `9c63839a7183`, construida el 2026-12-10).

La conversion emplea una matriz de importancia (imatrix) especifica para el modelo 1214 (`imatrix-DeepSeek-V4.1-Flash-1214.gguf` de Xylolabs, fusionada y con broadcast por experto), lo que permite asignar precision de forma diferenciada a cada experto. Las tablas hash de Engram se reconstruyen desde el tokenizador y la configuracion del 1214 (`engram-tables-1214-2d.safetensors`). No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo completion (`/v1/completions`); el endpoint de chat (`/v1/chat/completions`) devuelve 501 en radiance 2.9.0 porque el motor no puede parsear el `chat_template.jinja` del release.
- Contexto largo de hasta 1.048.576 tokens con YaRN x16, adecuado para documentos extensos y conversaciones multi-turno muy largas.
- Razonamiento con etiquetas think: el prompt crudo recomendado termina en la etiqueta de apertura de pensamiento.
- Capacidades derivadas del modelo base (codigo, matematicas, tool calling, agentes): no disponibles en la informacion proporcionada.
- Vision: desactivada en la conversion (modelo solo texto).
- Decodificacion especulativa: no disponible en esta version, el drafter DSpark no esta cuantizado y hay que servir con `num-speculative-tokens: 0`.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1M de tokens de contexto se puede cargar un monorepo o un corpus de documentacion completo en una sola peticion y hacer preguntas sobre el conjunto sin troceado ni recuperacion externa.
- Procesamiento de contratos y expedientes legales: el contexto de 1M tokens permite introducir varios documentos largos simultaneamente y extraer clausulas, comparar versiones o resumir expedientes completos.
- Generacion de codigo asistida sobre codebases grandes: el modelo puede recibir varios ficheros de contexto y generar parches o nuevas funciones coherentes con el resto del proyecto, siempre que se use el endpoint `/v1/completions` con el prompt crudo.
- Investigacion y sintesis bibliografica: ingestion de articulos completos o libros tecnicos para resumen, extraccion de datos y comparacion entre fuentes en una unica ventana.
- Servicio de inferencia self-hosted en cluster de GPUs AMD: el despliegue documentado con 4x R9700 y tp4 ofrece 74,3 tok/s por stream y 181,7 tok/s con 8 streams, suficiente para servir a varios usuarios concurrentes en un entorno interno.
- Evaluacion y benchmarking de cuantizaciones: el contenedor sirve como referencia reproducible (receta, imatrix e imagen Docker fijadas) para medir el impacto de IQ1_S/IQ2_XXS en calidad frente al checkpoint FP8/MXFP4 original.
- Prototipado de pipelines de contexto largo: util para validar arquitecturas de agentes o RAG que aprovechen ventanas de 1M tokens antes de migrar a hardware de mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de rendimiento del motor radiance 2.9.0 sobre 4x Radeon AI PRO R9700 con contexto de 1M y KV en fp8:

| Metrica | Valor |
|---|---|
| Smoke test (known-answer probes) | 8/8 PASS |
| Decode, 1 stream | 74,3 tok/s |
| Decode, 4 streams | 160,3 tok/s |
| Decode, 8 streams | 181,7 tok/s |
| Prefill, prompt de 2k | ~2,2k tok/s |
| Prefill, prompt de 8k | ~5,4k tok/s |

## Requisitos de hardware

- VRAM: el fichero de pesos ocupa 243,4 GiB; con `placement: expert_tiered` y `host-pool-mib: 200000` parte de los expertos se descargan a RAM de host, por lo que se necesita un host con al menos ~200 GiB de RAM disponible ademas de la VRAM de las GPUs.
- GPUs recomendadas: el despliegue documentado usa 4x AMD Radeon AI PRO R9700 con tensor paralelo 4 (`tp: 4`), KV cache en fp8 y `weights-disk-tier: true`.
- GPU de consumo: no cabe en una unica GPU de consumo; el modelo requiere un cluster multi-GPU con pooling de memoria.
- Opciones de despliegue: motor radiance 2.9.0 en contenedor (`docker.io/stilldeadcode/radiance:2.9.0`) con configuracion `configs/deepseek-v4.1-flash-1214-iq1s.yaml`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 74,3 tok/s por stream en decodificacion y ~2,2k/5,4k tok/s de prefill para prompts de 2k/8k tokens (medido en el hardware indicado).
- Nota operativa: usar `/v1/completions` con el prompt crudo `<｜begin▁of▁sentence｜><｜User｜>…<｜Assistant｜>` seguido de la etiqueta de apertura de pensamiento; `/v1/chat/completions` devuelve 501.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables ni especificaciones del modelo base que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del checkpoint original `deepseek-ai/DeepSeek-V4.1-Flash-1214`.
- Cuantizacion agresiva: los expertos enrutados estan en IQ1_S e IQ2_XXS, lo que implica perdida de calidad frente al checkpoint FP8/MXFP4 original; no hay benchmarks publicados que cuantifiquen esa degradacion.
- Sin vision: la capacidad multimodal se desactiva explicitamente en la conversion.
- Sin decodificacion especulativa: el drafter DSpark no esta cuantizado y hay que servir con `num-speculative-tokens: 0`, lo que limita el throughput en decodificacion.
- Endpoint de chat roto en radiance 2.9.0: el motor no parsea el `chat_template.jinja` del release y `/v1/chat/completions` responde 501; obliga a construir prompts crudos manualmente.
- Idiomas no documentados: no se especifica que lenguas soporta el modelo base.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad publicadas para esta cuantizacion; en tareas de contexto largo conviene validar las respuestas con fuentes.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; el mantenimiento y la reproducibilidad dependen de un unico autor.
- Dependencia de un motor especifico: el formato `.rad` solo es consumible por radiance, lo que limita la portabilidad frente a GGUF o safetensors.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/wimmmm/deepseek-v4.1-flash-1214-iq1s-radiance
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Imagen del motor radiance: docker.io/stilldeadcode/radiance:2.9.0
- Imatrix de referencia: Xylolabs `imatrix-DeepSeek-V4.1-Flash-1214.gguf` (no se proporciona URL directa)
