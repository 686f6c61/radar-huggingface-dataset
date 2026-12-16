# umzcio/Inkling-2-Small-EXL3-mul1-2.51bpw

## Resumen

Inkling-2-Small-EXL3-mul1-2.51bpw es una cuantizacion de baja precision del modelo Thinking Machines Inkling 2 Small, un mixture of experts (MoE) de 594.000 millones de parametros totales con 17.000 millones activos. La ha publicado el usuario umzcio en Hugging Face usando ExLlamaV3 y su codebook EXL3 `mul1`, con un promedio de 2,510 bits por peso en los expertos enrutados, atencion a 6 bits y cabeza de salida a 8 bits, mas la cabeza BF16 original y el modelo borrador DSpark para decodificacion especulativa. El resultado pesa 186,5 GiB.

El interes de esta ficha no esta en el modelo base en si, sino en la tecnica de cuantizacion selectiva por capas: en lugar de aplicar el mismo numero de bits a todos los expertos, se midio la divergencia KL de cada capa frente al modelo fuente sobre texto retenido y se asignaron 3 bits a 24 capas concretas (4, 13, 14, 16, 17, 21, 27 y de la 31 a la 47), manteniendo 2 bits en el resto. Segun el autor, esta mezcla logra KL 0,0243 y un 95,33 % de coincidencia en el token top frente a alternativas uniformes de 2,5 y 2,55 bits.

La relevancia practica es que demuestra que un MoE de 594B puede servirse en hardware modesto en terminos de memoria por GPU (dos DGX Spark, con GB10) manteniendo calidad casi identica al modelo de referencia en suites como GPQA, MMLU-Pro, AIME 2025, IFEval, LiveBench coding y RULER. La licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), transformer; modelo base Thinking Machines Inkling 2 Small; cuantizacion EXL3 `mul1` |
| Parametros totales | 594B (segun model card del pack) |
| Parametros activos | 17B |
| Longitud de contexto | 262.144 tokens (dos streams simultaneos en la configuracion servida) |
| Tipos de cuantizacion | EXL3 `mul1`: expertos enrutados a 2 bits (con 24 capas a 3 bits), atencion a 6 bits, cabeza de salida a 8 bits, cabeza BF16 original y borrador DSpark BF16; promedio 2,510 bits/peso en expertos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |
| Tamano del repo | 200,2 GB (186,5 GiB segun model card) |
| Libreria de inferencia | exllamav3 |
| Modelo base | thinkingmachines/Inkling-2-Small (checkpoint NVFP4 @e242a97e, configuracion del 17 de noviembre) |
| Descargas / likes | 4 / 1 |
| Creado / actualizado | 2026-12-16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 594B parametros totales y 17B activos por token. Esta publicacion es una cuantizacion post-entrenamiento, no un entrenamiento nuevo: se parte del checkpoint NVFP4 de Inkling 2 Small (revision @e242a97e) y se aplica el codebook EXL3 `mul1` de ExLlamaV3. La asignacion de bits no es uniforme: el autor midio, capa por capa, la divergencia KL frente al modelo fuente sobre texto retenido, y asigno 3 bits a las 24 capas cuyos expertos mas se beneficiaban de esa precision (capas 4, 13, 14, 16, 17, 21, 27 y 31 a 47), dejando el resto a 2 bits. La atencion se mantiene a 6 bits y la cabeza de salida a 8 bits, y se conserva la cabeza BF16 original junto con el borrador DSpark para decodificacion especulativa.

La innovacion tecnica destacable es doble. Por un lado, la cuantizacion selectiva por capa basada en KL, que supera a alternativas uniformes segun la tabla del autor: este pack obtiene KL 0,0243 con 95,33 % de mismo token top, frente a 0,0299 / 94,95 % de un pack uniforme de 2,5 bits y 0,0320 / 94,75 % del pack de Mia-AiLab a 2,55 bits. Por otro lado, el despliegue con la receta Inkling TensorFold v1.2 de Mia AI Lab mas parches 0090-0128 (repositorio zrresearch/inkling-2-sparks), que permite servir dos streams de 262.144 tokens con cache FP8 y borradores DSpark sobre dos DGX Spark. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de nivel alto: GPQA 89,4 y MMLU-Pro 87,3 en la suite Tier 2 del autor.
- Razonamiento matematico competitivo: AIME 2025 con 90,0.
- Seguimiento de instrucciones: IFEval 94,3.
- Generacion de codigo: LiveBench coding 75,0.
- Contexto largo: RULER 78,8 con ventanas de hasta 262.144 tokens.
- Decodificacion especulativa integrada mediante el modelo borrador DSpark, con respuestas greedy exactas cuando se activan cache de prompt y borradores.
- Capacidad de servir dos streams concurrentes de 262.144 tokens en la configuracion de dos DGX Spark.
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues y de vision o audio: no disponible.

## Casos de uso

- Analisis de repositorios completos y contexto largo: con 262.144 tokens por stream y RULER de 78,8, el modelo puede ingerir bases de codigo o documentacion extensa en una sola pasada, util para revision de codigo y preguntas sobre arquitecturas grandes.
- Razonamiento matematico y cientifico asistido: AIME 2025 de 90,0 y GPQA de 89,4 lo hacen adecuado para tutoria avanzada, generacion de problemas y verificacion de demostraciones en entornos de investigacion.
- Generacion de codigo en pipelines internos: LiveBench coding de 75,0 permite usarlo como generador en tareas de completado, refactorizacion y generacion de tests, siempre que se valide la salida con tests automaticos.
- Evaluacion comparativa de cuantizaciones: al ser un pack de referencia con KL y mismo token top medidos, sirve para calibrar otras cuantizaciones EXL3 del mismo modelo base frente a esta linea base.
- Despliegue on-premise en hardware de memoria unificada: 186,5 GiB encajan en dos DGX Spark con GB10, lo que permite servir un MoE de 594B en entornos sin acceso a clusters de GPU de datacenter.
- Servicio interactivo de baja concurrencia: con 38,2 / 71,7 / 93,6 tok/s por stream en prosa, codigo y prompts de conteo, es viable para asistentes internos con pocos usuarios simultaneos y respuestas largas.
- Seguimiento de instrucciones estructuradas: IFEval de 94,3 lo hace apto para generacion de informes con formato fijo y extraccion de campos en documentos extensos.

## Benchmarks y rendimiento

Resultados de la suite Tier 2 del autor, comparados con el pack de Mia-AiLab a 2,55 bits:

| Benchmark | Este pack (2,510 bpw) | Mia-AiLab EXL3 2,55 bpw |
|---|---|---|
| GPQA | 89,4 | 87,4 |
| MMLU-Pro | 87,3 | 87,0 |
| AIME 2025 | 90,0 | 89,2 |
| IFEval | 94,3 | 93,3 |
| LiveBench coding | 75,0 | 78,1 |
| RULER | 78,8 | 76,2 |

Metricas de fidelidad frente al modelo fuente:

| Pack | Bits por experto | KL | Mismo token top |
|---|---|---|---|
| Este pack | 2,510 | 0,0243 | 95,33 % |
| Todos los expertos a 2,5 bits | 2,5 | 0,0299 | 94,95 % |
| Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw | 2,55 | 0,0320 | 94,75 % |

Throughput medido por el autor con dos streams de 262.144 tokens, cache FP8 y borradores DSpark, un stream: 38,2 tok/s en prosa, 71,7 tok/s en codigo y 93,6 tok/s en prompts de conteo. Segun el autor, en la suite Tier 2 no difiere del build de Mia AI Lab en ningun test con p < 0,05. Las mediciones de velocidad y Tier 2 se hicieron con parches hasta 0118; en la imagen de release (hasta 0128) las filas de log-probabilidad en texto retenido y las respuestas greedy son identicas.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 186,5 GiB para los pesos EXL3, mas cache KV en FP8 y buffers de runtime; el autor lo sirve en dos DGX Spark con GB10.
- GPU recomendadas: dos DGX Spark (GB10) segun la configuracion de referencia; no se documentan otras configuraciones.
- Cabe en GPU consumer: no con los 186,5 GiB de pesos en una sola tarjeta; con dos DGX Spark se cubre por agregacion de memoria unificada. No hay datos de despliegue en RTX 4090 o similares.
- Opciones de despliegue: ExLlamaV3 (libreria declarada) y la receta Inkling TensorFold v1.2 con parches 0090-0128 del repositorio zrresearch/inkling-2-sparks. vLLM, llama.cpp, Ollama y TGI no estan soportados de forma documentada para este formato EXL3.
- Latencia y throughput: 38,2 tok/s en prosa, 71,7 tok/s en codigo y 93,6 tok/s en prompts de conteo con un stream; dos streams concurrentes de 262.144 tokens con cache FP8 y DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL / mismo token top) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (umzcio, EXL3 mul1 2,510 bpw) | 594B totales, 17B activos | 262.144 | KL 0,0243 / 95,33 % | Apache 2.0 | Hugging Face, 4 descargas |
| Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw | 594B totales, 17B activos | no disponible | KL 0,0320 / 94,75 % | Apache 2.0 (heredada) | Hugging Face |
| Pack uniforme de 2,5 bits (referencia del autor) | 594B totales, 17B activos | no disponible | KL 0,0299 / 94,95 % | no disponible | no disponible |
| thinkingmachines/Inkling-2-Small (modelo base) | 594B totales, 17B activos | no disponible | referencia | Apache 2.0 | Hugging Face |

En la suite Tier 2, este pack y el de Mia-AiLab no difieren de forma significativa en ningun test (p < 0,05); las diferencias puntuales son de +2,0 en GPQA, +0,3 en MMLU-Pro, +0,8 en AIME 2025, +1,0 en IFEval, -3,1 en LiveBench coding y +2,6 en RULER. No se dispone de comparativas con modelos de otros autores de tamano o categoria equivalentes.

## Limitaciones y advertencias

- Es una cuantizacion de muy baja precision (2 bits en la mayoria de expertos): aunque la KL medida es baja, puede degradar tareas no cubiertas por la suite Tier 2, especialmente generacion creativa larga o dominios especializados.
- El pack tiene 4 descargas y 1 like, y fue creado y actualizado el mismo dia; no hay validacion independiente de terceros.
- Los benchmarks y el throughput los reporta el propio autor; no hay replicacion externa publicada.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar las condiciones del modelo fuente Thinking Machines Inkling 2 Small antes de uso comercial.
- El despliegue documentado depende de una receta concreta (TensorFold v1.2 con parches 0090-0128) y de dos DGX Spark; fuera de esa configuracion no hay garantias de rendimiento ni de compatibilidad.
- El formato EXL3 de ExLlamaV3 limita la portabilidad: no es directamente cargable en vLLM, llama.cpp, Ollama o TGI.
- El modelo base es un MoE de 594B con 17B activos: el coste de memoria es alto aunque el coste por token sea bajo, lo que restringe el despliegue a entornos con memoria agregada suficiente.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; debe asumirse el comportamiento tipico de un LLM de su categoria y validarse en el dominio de aplicacion.
- Idiomas soportados: no disponible; no se garantiza un rendimiento multilingue homogeneo.

## Enlaces

- Hugging Face: https://huggingface.co/umzcio/Inkling-2-Small-EXL3-mul1-2.51bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio de despliegue (TensorFold + parches): https://github.com/zrresearch/inkling-2-sparks#low-bit-builds-on-tensorfold
- Articulo tecnico del autor: https://www.zrresearch.org/research/inkling-2-small-on-sparks
- Pack comparable de Mia AI Lab: https://huggingface.co/Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw
