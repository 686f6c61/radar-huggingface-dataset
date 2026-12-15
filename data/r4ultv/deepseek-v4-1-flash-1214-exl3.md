# r4ultv/DeepSeek-V4.1-Flash-1214-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3 es una cuantizacion no oficial de la comunidad del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario r4ultv. Se trata de un empaquetado en formato EXL3 (ExLlamaV3) con codebook MCG y una media de 2,70 bits por peso (bpw) en los expertos enrutados, disenado especificamente para que dos nodos NVIDIA DGX Spark (GB10) puedan servir el modelo con tensor-parallel 2. El modelo base es multimodal (image-text-to-text), conversacional, con 304.900.271.314 parametros en los metadatos del Hub y un repositorio de 405,1 GB repartido en 48 shards.

La relevancia de este pack es practica: reduce un modelo de mas de 300.000 millones de parametros a un tamano que cabe en hardware de escritorio de gama alta (dos DGX Spark con 128 GB de memoria unificada cada uno), manteniendo la mayoria de los tensores en los formatos originales de DeepSeek (MXFP8 para densos, atencion, expertos compartidos e indexer; MXFP4 para el drafter DSpark/MTP; BF16 para embeddings y vision; FP8 para las tablas Engram). El autor reporta resultados de calidad cercanos al checkpoint original en GSM8K, MMLU, tool calling, needle-in-a-haystack y una prueba de humo de vision.

No esta afiliado a DeepSeek. La licencia de los pesos es MIT, aunque la receta de servicio depende de vllm-exl3 con licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con expertos enrutados (MoE), drafter DSpark/MTP y tablas Engram; arquitectura deepseek_v41 |
| Parametros totales | 304.900.271.314 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 500K (ventana usada en la evaluacion del pack); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | EXL3 MCG trellis con K en {2, 3, 4} por capa y grupo de proyeccion (2,70 bpw promedio en expertos enrutados); lm_head en MXFP8; densos/atencion/expertos compartidos/indexer en MXFP8; drafter en MXFP4; embeddings y vision en BF16; Engram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); la dependencia vllm-exl3 de la receta de servicio es AGPL-3.0 |
| Formato de pesos | safetensors (48 shards + sidecars), libreria vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo mixture-of-experts con arquitectura deepseek_v41. El pack cuantizado solo re-codifica los expertos enrutados (40 capas x 384 expertos, originalmente en MXFP4) mediante EXL3 MCG trellis con K variable por capa y grupo de proyeccion, usando Hessianos de activacion reales. El resto de tensores conserva el formato fuente de DeepSeek: densos, atencion, expertos compartidos e indexer en MXFP8; el drafter DSpark/MTP en MXFP4; embeddings y vision en BF16; y las tablas Engram en FP8 (shards 47-48, leidas desde NVMe en tiempo de servicio). El lm_head se mantiene en MXFP8.

El proceso de cuantizacion capturo Hessianos capa a capa sobre 400.975 tokens de calibracion (211 secuencias que cubren chat, codigo, matematicas, herramientas, multilingue e imagenes, renderizadas con el encoding.py del propio checkpoint 1214). La codificacion se repartio en dos Sparks en paralelo (~13,4 h cada uno) usando el encoder de ExLlamaV3 1.5.1 (Viterbi tail-biting + reajuste de escalas). La asignacion de K por capa reutiliza el estudio de sensibilidad de 2,70 bpw de sfxnz sobre el checkpoint 1017, ya que 1214 comparte arquitectura y nombres de tensores, aunque el autor advierte que puede no ser optima para 1214. Los errores de codificacion medios relativos reportados son 0,320-0,338 para K=2, 0,159-0,172 para K=3, 0,087 para K=4 y 0,027 para el lm_head MXFP8, con 41 puertas unitarias superadas sin fallbacks.

Una modificacion importante respecto al checkpoint original: DeepSeek reparte los tensores de vision y aligner entre los shards 1 y 3-34, pero el cargador perezoso de vision de la receta solo lee un shard que contenga exclusivamente tensores de vision. Por eso el pack mueve todos los tensores de vision y aligner a model-00001-of-00048.safetensors, byte a byte identicos y verificados por checksum; sin ese cambio las imagenes se leen mal en silencio con los pesos 1214.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 500K tokens.
- Razonamiento con modo thinking activado por defecto (etiquetas think en la model card).
- Capacidades multimodales image-text-to-text: lectura de imagenes y texto combinados.
- Tool calling / function calling: el autor reporta 22/22 llamadas con argumentos exactos y 8/8 casos de no-llamada correcta.
- Razonamiento matematico: GSM8K con thinking activado 39/40 y con thinking desactivado 94/100.
- Recuperacion de informacion en contexto largo: needle-in-a-haystack 9/9 a 8k, 32k y 128k con 3 profundidades.
- Capacidades multilingues: no disponibles como dato explicito, aunque el conjunto de calibracion incluye datos multilingues.
- Soporte de agentes y razonamiento multi-paso: inferido del soporte de tool calling y del drafter MTP, sin mediciones especificas publicadas.
- Decodificacion especulativa mediante el drafter DSpark/MTP incluido en el pack.

## Casos de uso

- Servicio local de un modelo de 300B+ en dos DGX Spark: el pack esta dimensionado exactamente para tensor-parallel 2 sobre 2x GB10, permitiendo desplegar un modelo de frontera en hardware de escritorio de gama alta sin cluster de datacenter.
- Asistente conversacional con contexto muy largo: con 500K tokens de ventana y needle-in-a-haystack 9/9 hasta 128k, es adecuado para analisis de documentos extensos, revision de codebases completos o historiales de conversacion largos.
- Automatizacion de agentes con tool calling: los 22/22 argumentos exactos y 8/8 no-llamadas correctas lo hacen apto para pipelines de agentes que invocan APIs y funciones, con modo thinking para tareas de varios pasos.
- Analisis de imagenes y documentos escaneados: el pipeline image-text-to-text con tensores de vision en BF16 permite procesar capturas, diagramas o PDFs renderizados junto con texto.
- Generacion y revision de codigo asistida: el conjunto de calibracion incluye codigo y el modelo soporta tool calling, por lo que puede integrarse en asistentes de programacion o revision de pull requests.
- Razonamiento matematico en entornos educativos o de analisis: GSM8K 39/40 con thinking activado lo hace util para resolver problemas paso a paso con traza de razonamiento.
- Evaluacion y experimentacion con cuantizacion extrema: como referencia tecnica para investigadores que estudian EXL3 MCG a 2,70 bpw y su impacto en calidad frente al checkpoint original.

## Benchmarks y rendimiento

Resultados reportados por el autor con quality_eval.py --full sobre 2x DGX Spark (2026-12-15, ventana 500K, thinking activado por defecto). La columna 1017 corresponde al pack publicado por sfxnz.

| Prueba | Este pack (1214) | Pack sfxnz 1017 |
|---|---|---|
| NLL teacher-forced, 40 pasajes | 0,1438 nats/token | 0,1458 |
| GSM8K-100, thinking off | 94/100 (IC 87,5-97,2%) | 98/100 |
| GSM8K-40, thinking on | 39/40 | 38/40 |
| MMLU 4x57 | 214/228 (93,9%) | 211/228 (92,5%) |
| Tool calls | 22/22 args exactos, 8/8 no-call | igual |
| Needle 8k / 32k / 128k x 3 profundidades | 9/9 | 9/9 |
| Prueba de humo de vision | pass | pass |
| Decodificacion single-stream, thinking off | ~52 tok/s (una respuesta de 469 tokens, incl. TTFT) | 51-54 tok/s |

Advertencias del propio autor: NLL y MMLU no son directamente comparables entre checkpoints; la caida de GSM8K con thinking off puede venir del modelo 1214 o de la cuantizacion, y este build no puede distinguirlo; no se ha ejecutado ninguna medicion KL frente al modelo sin cuantizar.

## Requisitos de hardware

- VRAM/memoria: el pack ocupa 405,1 GB (377,2 GiB) en disco, incluyendo dos shards Engram de ~101 GB cada uno. El diseno apunta a 2x NVIDIA DGX Spark (GB10) con tensor-parallel 2, es decir, ~128 GB de memoria unificada por nodo.
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10) es el objetivo declarado. No hay datos de despliegue en A100, H100 ni RTX 4090.
- GPU consumer: no cabe en una RTX 4090 (24 GB) ni en GPUs de consumo individuales; requiere el par de DGX Spark o hardware equivalente con ~256 GB agregados.
- Opciones de despliegue: vLLM con la receta sfxnz/DeepSeek-V4.1-Flash-1017-EXL3-2.7bpw-vLLM-2x-DGX-Spark (imagen dsv41-flash-exl3-sm121:e22-perf7). Los wheels estandar de vLLM y ExLlamaV3 no cargan este pack.
- Almacenamiento: se recomienda mantener Hugging Face Xet activado; las tablas Engram (shards 47-48) se leen desde NVMe en tiempo de servicio.
- Latencia y throughput: ~52 tok/s en decodificacion single-stream con thinking off, medido sobre una respuesta de 469 tokens incluyendo TTFT, en 2x DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r4ultv/DeepSeek-V4.1-Flash-1214-EXL3 (este) | 304,9B (metadatos Hub) | 500K (evaluado) | EXL3 2,70 bpw MCG | MIT (pesos); AGPL-3.0 en receta | HF, 0 descargas, 0 likes |
| sfxnz/DeepSeek-V4.1-Flash-1017-EXL3 | no disponible | no disponible | EXL3 2,70 bpw MCG | no disponible | HF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MXFP8/MXFP4/BF16/FP8 originales | MIT | HF |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | no disponible | HF |

No se dispone de datos de parametros, contexto ni licencia de los checkpoints base ni del pack 1017 mas alla de lo citado en la model card.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta afiliada a DeepSeek y no ha pasado por validacion del equipo original; el rendimiento puede diferir del checkpoint sin cuantizar.
- Asignacion de K no optimizada para 1214: reutiliza el estudio de sensibilidad del checkpoint 1017; el autor advierte que puede no ser optima para 1214.
- Sin medicion KL frente al modelo sin cuantizar: no hay cuantificacion del dano de la cuantizacion respecto al original.
- Caida en GSM8K con thinking off: 94/100 frente a 98/100 del pack 1017; el autor no puede atribuirla al modelo o a la cuantizacion.
- Cargador de vision modificado: los tensores de vision se movieron a un shard especifico para evitar lecturas erroneas silenciosas; usar recetas distintas a la indicada puede romper la vision.
- Receta de servicio no estandar: los wheels estandar de vLLM y ExLlamaV3 no cargan el pack; se requiere la imagen y receta de sfxnz.
- Dependencia AGPL-3.0: la receta de servicio usa vllm-exl3 con licencia AGPL-3.0, lo que puede afectar a despliegues comerciales aunque los pesos sean MIT.
- Idiomas soportados no disponibles: no se especifica la cobertura linguistica del modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo LLM de gran tamano, requiere validacion en produccion.
- Sesgos conocidos: no disponibles.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado el pack de forma independiente.
- Tamano de almacenamiento: 405,1 GB en disco mas los dos shards Engram de ~101 GB implican requisitos de NVMe y ancho de banda considerables.

## Enlaces

- Hugging Face del pack: https://huggingface.co/r4ultv/DeepSeek-V4.1-Flash-1214-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack de referencia 1017: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1017-EXL3
- Receta de servicio 2x DGX Spark: https://github.com/sfxnz/DeepSeek-V4.1-Flash-1017-EXL3-2.7bpw-vLLM-2x-DGX-Spark
- Commit del modelo base citado: 8108c1f477ea07125394e8be834696f6f9b13cfe
