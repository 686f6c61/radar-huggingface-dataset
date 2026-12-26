# sepsy070716/Qwen4-35B-A3B-AMQ3-Mixed43-MTP

## Resumen

Qwen4-35B-A3B-AMQ3-Mixed43-MTP es una cuantizacion hibrida de 4 y 3 bits del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario sepsy070716 en formato MLX para Apple Silicon. Incluye un runtime propio sin dependencias externas que combina tres tecnicas: cuantizacion sensible a la capa (AMQ 3.0), una tabla de embeddings N-gram `ple_ngram` de 20B parametros mantenida en SSD mediante `DiskNGramEmbedding`, y decodificacion especulativa con 31 tensores MTP nativos cuantizados.

El checkpoint ocupa 18.8 GB en el repositorio y el autor reporta un pico de 17.22 GiB de RAM unificada en un Apple M4 de 32 GB con el MTP en 8 bits, frente a los 23.76 GiB con swap de la variante uniforme de 3 bits. Segun la model card, esta configuracion alcanza 76/80 (95.0%) en Chat ARC-val y 30.4-30.6 tok/s en decodificacion estandar, subiendo a 44.85 tok/s con MTP y una tasa de aceptacion del 86.8%-93.5%.

Es relevante ahora porque demuestra un patron practico para ejecutar modelos MoE grandes en equipos de consumo Apple: en lugar de comprimir agresivamente todas las capas, se degrada a 3 bits solo el bloque central de capas lineales y se delega la tabla de embeddings de mayor tamano a almacenamiento en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas de atencion lineal (GatedDeltaNet) y atencion completa, mas indexador QSA y HyperConnection segun la model card |
| Parametros totales | 35B (segun el identificador del modelo base Qwen/Qwen4-35B-A3B); recuento de parametros no verificado |
| Parametros activos | 3B (segun el identificador A3B del modelo base); recuento de parametros no verificado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta 4-bit/3-bit con grupo g=64: 4-bit en pesos criticos no-MoE, capas MoE L0-L3 y L36-L39 y las 10 capas de atencion completa (16/40 capas); 3-bit en las 24 capas MoE lineales centrales. MTP en 4-bit (484 MB) o 8-bit (913 MB). Tabla `ple_ngram` en 4-bit (11.52 GB) en SSD |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros totales con 3B activos por token, segun la nomenclatura del identificador. La model card indica que el modelo original incorpora capas de atencion completa y capas de atencion lineal basadas en GatedDeltaNet, un indexador QSA, mecanismo HyperConnection y una pila de 40 capas con 10 de atencion completa. No se detalla en la informacion disponible el dataset de entrenamiento, el numero de tokens ni si se emplearon RLHF o DPO.

Sobre esa base, el autor aplica tres modificaciones tecnicas. La primera es AMQ 3.0, una cuantizacion mixta con g=64 que mantiene 4 bits en `embed_tokens`, `lm_head`, capas de atencion lineal, atencion completa, `shared_expert` y router, ademas de las capas MoE de los extremos (L0-L3 y L36-L39), y baja a 3 bits las 24 capas lineales centrales. La segunda es `DiskNGramEmbedding`, que mantiene la tabla `ple_ngram` de 20B parametros (11.52 GB en 4 bits) fuera de la RAM mediante `os.pread` paralelo con 16 hilos y dequantizacion en un solo kernel `mx.dequantize`. La tercera es un MTP nativo de 31 tensores (FullAttention, QSAIndexer, MoE de 256 expertos, HyperConnection y normalizacion RMSNorm plegada 1+w) con gestion de estado perezosa de GatedDeltaNet, PLE y KVCache que evita la reproduccion de las 40 capas cuando se rechaza un borrador especulativo, y drafting adaptativo con umbral de confianza.

## Capacidades

- Generacion de texto en el modelo base.
- Razonamiento multi-paso y prompt chaining, segun la arquitectura MoE del modelo base.
- Generacion y comprension de codigo, segun las capacidades tipicas del modelo base; no verificado en la model card.
- Capacidades multilingues: no verificadas (la model card solo reporta perplejidad en EN y KO en sus benchmarks).
- Decodificacion especulativa integrada con MTP nativo de 31 tensores y tasas de aceptacion reportadas del 84.9%-93.5%.
- Ejecucion con estado de contexto gestionado de forma perezosa (GatedDeltaNet + PLE + KVCache) sin reproduccion completa en rechazos de borrador.
- Ejecucion en Apple Silicon con pico de RAM reducido por el almacenamiento en SSD de la tabla N-gram.
- Tool calling, function calling y modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en Apple Silicon de 32 GB: la configuracion mixed43 con MTP en 8 bits cabe en 17.22 GiB de RAM unificada, permitiendo ejecutar el modelo completo sin swap en un M4 de 32 GB.
- Prototipos de agentes y generacion larga en portatil: la decodificacion especulativa con MTP eleva el throughput a 44.85 tok/s, lo que reduce la latencia percibida en flujos multi-turno sobre hardware de consumo.
- Evaluacion de tecnicas de cuantizacion sensible a capas: el repositorio permite comparar directamente uniforme 3/4-bit frente a mixed43 con los mismos benchmarks (Chat ARC-val, NLL EN/KO), util para investigar cuantizacion de MoE.
- Servidor de inferencia de baja latencia en estaciones de trabajo Mac Studio con RAM unificada amplia, aprovechando el MTP para priorizar una mayor tasa de generacion.
- Reduccion de huella de memoria en entornos con restricciones de RAM mediante el patron `DiskNGramEmbedding`, aplicable cuando la tabla de embeddings domina el presupuesto de memoria.
- Evaluacion comparativa de calidad de cuantizacion por idioma: los datos de NLL en EN (3.522) y KO (3.187) del modelo sirven de referencia para medir el impacto de 3 bits en distintas lenguas.

## Benchmarks y rendimiento

Datos publicados en la model card (Apple M4, 32 GB de memoria unificada):

| Variante | RAM pico | Chat ARC-val (80) | NLL EN (PPL) | NLL KO (PPL) | Decodificacion estandar | MTP pico | Aceptacion MTP |
|---|---:|---:|---:|---:|---:|---:|---:|
| Uniforme 3bit-g64 (N-gram en RAM) | 23.76 GiB (con swap) | no disponible | 4.064 (58.2) | 3.714 (41.0) | 0.03 tok/s | no disponible | no disponible |
| Uniforme 4bit-g64 + SSD N-gram + MTP 8-bit | 19.47 GiB | no disponible | 3.838 (46.4) | 3.193 (24.4) | 29.4-30.4 tok/s | 47.00 tok/s | 80.0%-97.65% |
| AMQ 3.0 mixed43 + SSD N-gram + MTP 8-bit | 17.22 GiB | 76/80 (95.0%) | 3.522 (33.8) | 3.187 (24.2) | 30.4-30.6 tok/s | 44.85 tok/s | 86.8%-93.5% |
| AMQ 3.0 mixed43 + SSD N-gram + MTP 4-bit | 16.82 GiB | 76/80 (95.0%) | 3.522 (33.8) | 3.187 (24.2) | 27.9-29.1 tok/s | 38.13 tok/s | 84.9%-92.8% |

No se proporcionan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. Los datos anteriores corresponden a evaluaciones propias del autor.

## Requisitos de hardware

- VRAM/RAM unificada estimada: entre 16.82 GiB y 17.22 GiB de pico para mixed43 con SSD N-gram y MTP de 4 u 8 bits, medidos por el autor en un Apple M4 de 32 GB. El checkpoint ocupa 18.8 GB en disco.
- GPU recomendadas: no disponibles. El runtime esta diseñado y medido exclusivamente para Apple Silicon con memoria unificada; no se aportan datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 32 GB de memoria unificada segun las mediciones del autor; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: runtime propio de MLX invocado con `python -m amq3.qwen4_fast_mtp --base ./qwen4-amq3-mixed43 --mtp-bits 8 --max-tokens 128`. vLLM, llama.cpp, Ollama y TGI no estan soportados en la informacion disponible.
- Latencia y throughput: 30.4-30.6 tok/s en decodificacion estandar y hasta 44.85 tok/s con MTP (8-bit) para mixed43 en Apple M4. El autor reporta 0.03 tok/s para la variante uniforme de 3 bits por el swap.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AMQ3-Mixed43-MTP (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, formato MLX | 76/80 Chat ARC-val, 44.85 tok/s MTP en M4 |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | Apache 2.0 (segun este repo) | Hugging Face | no disponible en la informacion proporcionada |
| Uniforme 4bit-g64 + SSD N-gram + MTP 8-bit (variante del mismo autor) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | 19.47 GiB RAM, 47.00 tok/s MTP, NLL EN 3.838 |
| Uniforme 3bit-g64 (variante del mismo autor) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | 23.76 GiB con swap, 0.03 tok/s, NLL EN 4.064 |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria de terceros.

## Limitaciones y advertencias

- El recuento de parametros (35B totales / 3B activos) no esta verificado y proviene unicamente del identificador del modelo base; el tamano de pesos no debe inferirse de el.
- Rendimiento medido exclusivamente en Apple M4 por el autor; no hay datos en otras GPUs ni en servidores.
- Los benchmarks son evaluaciones propias reducidas (Chat ARC-val con 80 muestras y NLL en EN/KO) y no equivalen a benchmarks estandar completos; el modelo puede comportarse peor en otras tareas.
- La arquitectura y las capacidades exactas del modelo base Qwen4-35B-A3B no se detallan en la informacion disponible; las capacidades listadas se inferyen de la model card y pueden no estar verificadas.
- El runtime depende de SSD para la tabla `ple_ngram`; un almacenamiento lento puede degradar la decodificacion.
- La cuantizacion a 3 bits en 24 capas MoE introduce perdida de calidad frente a BF16, no cuantificada con benchmarks estandar.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 heredada del modelo base; verificar el cumplimiento de atribucion al usar derivados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sepsy070716/Qwen4-35B-A3B-AMQ3-Mixed43-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en la model card)
