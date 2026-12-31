# Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix

## Resumen

OmniEVIE-4B-Tenstorrent-Tensix es una cuantizacion en BFP8 (block-16) del modelo multimodal de recuperacion tencent/OmniEVIE-4B, publicada por Xylolabs y orientada a hardware Tenstorrent Tensix (Blackhole). El paquete incluye la torre de vision, la proyeccion de recuperacion, la query gate, el procesador y el tokenizador del checkpoint original, y se distribuye bajo licencia Apache 2.0 con un total de 9,1 GB en el repositorio.

El cambio fundamental respecto al modelo base es la conversion de 248 matrices lineales del backbone de texto a bfloat8_b con granularidad de bloque de 16 elementos mediante la herramienta tensix-bfp-gptq; las embeddings, normas, parametros conv1d/SSM, la torre de vision y la query gate permanecen en BF16/FP32. Segun la model card, la perdida medida frente al BF16 original es de 0,0605 de KL en WikiText-2 y una caida de 4,81 puntos porcentuales en la concordancia top-1, sin diferencia apreciable en recuperacion CIRR.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de recuperacion multimodal de 4.000 millones de parametros en un TT-QuietBox 2 con un unico chip Blackhole p300c, con 3.169,88 tok/s de prefill y 80,63 tok/s de decodificacion a batch 1 en texto trazado, consumiendo 75,4 W y 0,827 J/token. No obstante, la ruta de ejecucion documentada en la propia model card emplea PyTorch con CUDA y FlashAttention 2, y el despliegue nativo depende de utilidades propias del autor (tensix-runner, tensix-kernels) no integradas en ecosistemas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de recuperacion (backbone de texto `qwen3_5` con componentes conv1d/SSM); torre de vision y query gate integradas |
| Parametros totales | 4 B (segun el identificador del modelo y el modelo base tencent/OmniEVIE-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 block-16 (`bfloat8_b`) en 248 matrices lineales de texto; BF16/FP32 en embeddings, normas, conv1d/SSM, torre de vision y query gate |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con avisos y licencia upstream incluidos) |
| Formato de pesos | safetensors; libreria `omnievie` |
| Pipeline | feature-extraction (recuperacion multimodal) |
| Tamano del repositorio | 9,1 GB |
| Hardware objetivo | Tenstorrent Tensix / Blackhole |

## Arquitectura y entrenamiento

El modelo es una cuantizacion derivada del checkpoint tencent/OmniEVIE-4B fijado en el commit `5a23e3fef7af4c5938bb181eb5c6fbc7bf17e7b2`. El paquete conserva la arquitectura completa de recuperacion: torre de vision para procesar imagenes, proyeccion de recuperacion para alinear modalidades, query gate para filtrar o ponderar consultas y el backbone de texto, que la model card identifica como `qwen3_5` e incluye parametros de tipo conv1d/SSM ademas de las proyecciones de atencion.

La innovacion tecnica concreta de esta publicacion es la cuantizacion BFP8 con bloque de 16 elementos aplicada a 248 matrices lineales del backbone de texto, realizada con tensix-bfp-gptq y orientada a las unidades de computo por bloques del hardware Tensix. No se documenta un reentrenamiento posterior a la cuantizacion ni proceso de preferencias (RLHF/DPO); se trata de una transformacion post-entrenamiento sobre el checkpoint original. Tampoco se detalla en la informacion disponible el corpus de entrenamiento, el numero de tokens vistos por el modelo base ni la composicion del dataset.

## Capacidades

- Recuperacion multimodal imagen-texto y texto-imagen mediante representaciones de embeddings generadas por la torre de vision y la proyeccion de recuperacion.
- Extraccion de features para indexacion y busqueda vectorial (pipeline feature-extraction).
- Filtrado y ponderacion de consultas mediante la query gate, que se inicializa desde la misma carpeta que el codificador.
- Procesamiento de texto con un backbone de 4 B de parametros, suficiente para consultas largas y reordenamiento de candidatos.
- Generacion de texto con el backbone de texto en modo trazado (la model card reporta coincidencia 32/32 en decodificacion greedy-32 entre modo eager y trazado).
- Ejecucion nativa en hardware Tenstorrent Blackhole (TT-QuietBox 2) a traves de tensix-runner y tensix-kernels.
- Soporte de inferencia en CUDA con el paquete `omnievie` de Tencent y FlashAttention 2.
- Tool calling, agentes, capacidades matematicas avanzadas, audio y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda y recuperacion de imagenes por descripcion textual: indexar un catalogo con la torre de vision y servir consultas en lenguaje natural con la query gate; el modelo base esta disenado para esta tarea y la cuantizacion apenas altera el recall (198/256 frente a 198/256 en CIRR Recall@1).
- Reordenamiento (reranking) de resultados de busqueda multimodal: usar los embeddings del modelo para reordenar el top-k devuelto por un indice vectorial ligero, donde la perdida de 0,0605 de KL frente a BF16 es aceptable.
- Despliegue en infraestructura Tenstorrent: ejecutar el modelo en un TT-QuietBox 2 con un chip Blackhole p300c, con 91,18 tok/s sostenidos en tg512 y 0,827 J/token, para equipos con restricciones de consumo de 180 W TDP.
- Recuperacion en entornos aislados sin GPUs NVIDIA: al existir un paquete de cuantizacion especifico para Tensix, el modelo puede servir en bastidores con aceleradores Blackhole donde CUDA no esta disponible.
- Filtrado o enrutamiento de consultas: emplear la query gate incluida en el paquete para decidir si una consulta requiere recuperacion multimodal o puede resolverse con texto, integrándola en un pipeline de atencion al cliente o buscador interno.
- Indexacion de colecciones documentales con imagenes: procesar articulos, fichas de producto o informes con figuras y construir un indice unico multimodal para recuperacion posterior, aprovechando que el reparto de pesos ocupa 9,1 GB.
- Evaluacion comparativa de cuantizacion: usar el paquete como referencia para medir el impacto de BFP8 block-16 frente a BF16 en tareas de recuperacion, ya que la model card publica el subconjunto CIRR de 256 consultas y 2.197 imagenes candidatas junto con resultados CSV.

## Benchmarks y rendimiento

Precision (emulacion en CUDA, evaluando representaciones BF16 de los pesos de la rejilla BFP):

| Checkpoint | WikiText-2 KL vs BF16 | WikiText-2 top-1 agreement | CIRR Recall@1 | IC 95% pareado vs BF16 |
|---|---:|---:|---:|---:|
| Tencent BF16 | 0,000000 | 100,000% | 198/256 (77,34%) | Referencia |
| Xylolabs BFP8 | 0,060509 | 95,187% | 198/256 (77,34%) | [-1,53, +1,53] pp |

CIRR se evalua sobre un subconjunto fijo de 256 consultas y 2.197 imagenes candidatas (1.000 candidatas por consulta).

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, Blackhole p300c de 180 W TDP, batch 1, backbone de texto trazado `qwen3_5`):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg512 (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8/` | 1 | 3.169,88 | 80,63 | 81,47 | 91,18 | 75,4 | 0,827 |

Software de referencia: tensix-runner del 2026-12-21, tensix-kernels del 2026-12-20 y TT-NN 0.83.0.

## Requisitos de hardware

- VRAM o memoria de acelerador estimada para inferencia: el repositorio ocupa 9,1 GB, cantidad que sirve como cota superior practica del peso en la configuracion BFP8 con torre de vision y query gate incluidas; no se publican mediciones de memoria pico en ejecucion.
- GPU recomendadas: la model card documenta inferencia en CUDA con FlashAttention 2, pero no especifica modelos concretos de GPU. No disponible la lista de GPUs soportadas.
- Hardware alternativo: Tenstorrent Blackhole p300c en configuracion TT-QuietBox 2 con un chip, medido a 3.169,88 tok/s de prefill y 80,63 tok/s de decodificacion.
- Encaje en GPU de consumo (RTX 4090, etc.): no documentado. Con 9,1 GB de pesos en disco, un modelo de 4 B en bfloat8_b podria caber en tarjetas con 12 GB o mas, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: paquete `omnievie` de Tencent sobre PyTorch con CUDA y FlashAttention 2; tensix-runner y tensix-kernels para Tenstorrent. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prefill pp512 de 3.169,88 tok/s, decode tg128 de 80,63 tok/s, decode d4096 de 81,47 tok/s y sostenido tg512 de 91,18 tok/s en un chip Blackhole, batch 1. Latencia por peticion no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs OmniEVIE-4B-Tenstorrent-Tensix | 4 B | no disponible | CIRR R@1 77,34% (256 consultas); KL 0,0605 vs BF16 | Apache 2.0 | Hugging Face |
| tencent/OmniEVIE-4B (BF16) | 4 B | no disponible | CIRR R@1 77,34% (referencia) | Apache 2.0 | Hugging Face |
| Tenstorrent/retrieval-embed | no disponible | no disponible | no disponible | no disponible | no disponible |
| BGE-M3 / alternativa de recuperacion multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos verificables en la informacion proporcionada es frente al checkpoint BF16 de origen: misma recuperacion CIRR (198/256) y una perdida de concordancia top-1 de 4,81 pp en WikiText-2. No se dispone de cifras para modelos comparables de terceros.

## Limitaciones y advertencias

- La precision reportada se ha obtenido mediante emulacion en host CUDA, no en hardware Tensix real; la model card lo indica expresamente, por lo que los resultados en el chip pueden variar.
- La evaluacion de recuperacion se limita a un subconjunto fijo de 256 consultas, con un intervalo de confianza pareado de [-1,53, +1,53] pp: la muestra es pequena y no permite descartar degradaciones menores.
- Existe una perdida medible frente a BF16 (KL de 0,0605 y 95,187% de concordancia top-1 en WikiText-2), relevante en tareas de generacion o reordenamiento sensible al orden de tokens.
- Los datos sobre idiomas soportados no estan disponibles; no debe asumirse cobertura multilingue sin evaluacion propia.
- No hay informacion sobre sesgos del modelo base ni sobre riesgos de alucinacion en la model card; la recuperacion multimodal hereda los sesgos del modelo tencent/OmniEVIE-4B.
- La longitud de contexto no esta documentada, lo que impide planificar cargas con documentos largos sin pruebas previas.
- No es un proyecto oficial de Tenstorrent: la model card declara explicitamente que se trata de un proyecto comunitario independiente sin afiliacion ni patrocinio, y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La inferencia fuera de Tenstorrent exige el paquete `omnievie` de Tencent, que debe pasarse la misma carpeta al encoder y a la query gate; no hay integracion documentada con servidores de inferencia convencionales.
- El despliegue en Tensix depende de versiones concretas de tensix-runner, tensix-kernels y TT-NN 0.83.0, lo que introduce acoplamiento de version en entornos de produccion.
- Si bien la licencia Apache 2.0 permite uso comercial, la licencia y los avisos upstream deben conservarse en la redistribucion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue actualizado por ultima vez el 28 de diciembre de 2026: es un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- [Hugging Face: Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix)
- [Modelo base: tencent/OmniEVIE-4B (checkpoint 5a23e3f)](https://huggingface.co/tencent/OmniEVIE-4B/tree/5a23e3fef7af4c5938bb181eb5c6fbc7bf17e7b2)
- [Guia de ejecucion en el Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/omnievie-4b-tenstorrent-tensix/)
- [Repositorio tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Repositorio tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
- [Codigo de inferencia de Tencent/OmniEVIE](https://github.com/Tencent/OmniEVIE/tree/af998169e5c5edd50ab1f2b6aa21d2c47e21654a)
- [Carpeta bfp8](https://huggingface.co/Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix/tree/main/bfp8)
- [Detalles de benchmark (BENCHMARKS.md)](https://huggingface.co/Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md)
- [Resultados en CSV](https://huggingface.co/Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix/blob/main/accuracy.csv)
- [Subconjunto CIRR](https://huggingface.co/Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix/blob/main/cirr-subset.json)
- [Licencia](https://huggingface.co/Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix/blob/main/LICENSE.txt)
- [Avisos](https://huggingface.co/Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix/blob/main/NOTICE)
