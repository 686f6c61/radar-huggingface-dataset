# tensorninja2/qwen4-35b-a3b-embedding-1

## Resumen

qwen4-35b-a3b-embedding-1 es un adaptador LoRA que convierte el modelo de lenguaje Qwen4-35B-A3B (arquitectura MoE, 35B parametros con aproximadamente 3B activos, segun el identificador del modelo) en un codificador de texto para generacion de embeddings. Lo desarrolla el usuario tensorninja2 y se distribuye bajo licencia Apache 2.0. Resuelve el problema de obtener representaciones vectoriales densas de alta calidad reutilizando los pesos residentes de un modelo de chat ya desplegado, sin necesidad de cargar un modelo de embeddings independiente.

La innovacion principal es el uso de anchos Matryoshka (truncables) desde 64 hasta 2.048 dimensiones, lo que permite ajustar el coste de almacenamiento y busqueda vectorial sin reentrenar. El adaptador alcanza una media de 0,676 en siete tareas MTEB a ancho completo, frente a 0,738 de su profesor de destilacion Qwen3-Embedding-8B y 0,678 de qwen3.8-27b-embedding-2.

Es relevante ahora porque demuestra que un unico modelo base puede servir simultaneamente para chat, toma de decisiones y embeddings mediante conmutacion de adaptadores, reduciendo el coste de VRAM en despliegues locales. El formato de pesos es propietario (`.ninfer`) y requiere el runtime NInfer-4090, lo que limita su portabilidad fuera del ecosistema del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32) sobre Qwen4-35B-A3B (MoE con atencion dispersa, Gated DeltaNet e hyper-connections) mas cabeza lineal 2.048 x 2.048 |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen4-35B-A3B tiene 35B |
| Parametros activos | Aproximadamente 3B (modelo base, segun el identificador A3B) |
| Longitud de contexto | Hasta 32.768 tokens configurados en el servidor (`--max-context 32768`); limite por item de 8.192 tokens |
| Tipos de cuantizacion | Pesos del modelo base servidos en 4-bit y 5-bit (expertos enrutados) y 8-bit (pesos densos); KV cache en `rk4v4` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (propietario, 24.486.387 bytes); no compatible con PEFT, Transformers, Sentence Transformers ni GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre la consulta de atencion dispersa (con su puerta de salida), clave, valor y salida, la salida de Gated DeltaNet y la proyeccion descendente del experto compartido. Los expertos enrutados no llevan LoRA. Sobre la salida del mezclador de hyper-connections final, en el token de fin de texto, se aplica una cabeza lineal con sesgo de 2.048 x 2.048 que produce un vector por item. La cabeza se inicializo con las componentes principales de las salidas agrupadas sobre 4.096 filas.

El entrenamiento consistio en una epoca sobre 68.000 registros (43.860 de retrieval, 8.840 de clasificacion, 6.120 de clustering, 6.120 de NLI y 3.060 de STS), en 532 pasos de 128 registros con tasa de aprendizaje 1e-4 y semilla 0. El conjunto mezcla retrieval general, NLI, QA, STS, clasificacion y clustering de conjuntos publicos con consultas tecnicas sinteticas sobre codigo, QA tecnico y documentacion. La funcion de perdida es la InfoNCE de Qwen3-Embedding con negativos duros. El entrenamiento duro 26 horas y alcanzo un pico de 21,2 GiB en una RTX 4090 de 24 GB, con los expertos enrutados congelados en sus formatos servidos de 4 y 5 bits y los pesos densos decodificados desde 8 bits.

## Capacidades

- Generacion de embeddings de texto para retrieval, clasificacion, clustering y similitud semantica.
- Anchos Matryoshka truncables: 64, 128, 256, 512, 1.024 y 2.048 dimensiones entrenadas; la API acepta cualquier ancho entre 64 y 2.048.
- Vectores unitarios devueltos por el servidor, de modo que el producto escalar equivale a la similitud coseno.
- Instruccion configurable por peticion (`instruction`), con valor por defecto "Represent this document for retrieval.".
- Conmutacion de adaptadores sobre los mismos pesos residentes que el chat y las decisiones (hasta 2 slots LoRA configurados).
- API compatible con el endpoint `/v1/embeddings` del SDK de OpenAI en Python.
- Procesamiento por lotes concurrente (probado con 3 clientes enviando 64 items por peticion).
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento: es exclusivamente un extractor de caracteristicas.

## Casos de uso

- Busqueda semantica en documentacion tecnica: el adaptador se entreno con consultas sinteticas sobre codigo y documentacion, por lo que indexar manuales y recuperar fragmentos relevantes con ancho 256 o 512 reduce el almacenamiento sin perder precision apreciable (MTEB 0,664 a 256 frente a 0,676 a ancho completo).
- Sistemas RAG sobre el mismo modelo base: al compartir pesos con Qwen4-35B-A3B, un unico servidor puede generar embeddings de los documentos y, con otro adaptador, redactar la respuesta, evitando cargar dos modelos en VRAM.
- Clasificacion de tickets y correo: las representaciones a 64 dimensiones mantienen un MRR@10 de 0,888 en el split de desarrollo, suficiente para un clasificador ligero de bajo coste sobre categorias como Banking77 (0,772 a ancho completo).
- Deduplicacion y clustering de articulos o issues: el modelo se entreno con 6.120 registros de clustering y devuelve vectores normalizados, adecuados para agrupar por similitud coseno con umbrales fijos.
- Deteccion de similitud entre pares de frases: los 3.060 registros de STS y las tareas STSBenchmark y STS12 del panel MTEB lo hacen util para puntuar equivalencia semantica en control de calidad de traducciones o resumenes.
- Filtrado previo en pipelines de moderacion o recomendacion: a 64 dimensiones y 95,5 items/s en una RTX 4090, puede prefiltrar grandes volumenes antes de un reranker mas costoso.
- Recuperacion multilingue: no disponible, ya que la model card no documenta cobertura de idiomas.

## Benchmarks y rendimiento

Resultados medidos el 2026-12-13 en una RTX 4090 con KV `rk4v4`. Cada celda es Qwen4 embedding-1 / Qwen3.8 embedding-2 / Inkling embedding-1. Ancho completo: 2.048 para Qwen4, 4.096 para Qwen3.8 y 2.304 para Inkling.

| Ancho | MRR@10 desarrollo | Media MTEB | nDCG@10 panel de release |
|---:|---:|---:|---:|
| 64 | 0,888 / 0,900 / 0,865 | 0,625 / 0,626 / 0,577 | 0,990 / 0,991 / 0,987 |
| 256 | 0,932 / 0,935 / 0,916 | 0,664 / 0,662 / 0,630 | 0,997 / 0,995 / 0,995 |
| 1.024 | 0,938 / 0,942 / 0,924 | 0,676 / 0,674 / 0,649 | 0,998 / 0,998 / 0,996 |
| Completo | 0,939 / 0,941 / 0,924 | 0,676 / 0,678 / 0,654 | 0,998 / 0,997 / 0,996 |

Desglose por tarea MTEB a ancho completo frente a qwen3.8-27b-embedding-2: NFCorpus 0,409 frente a 0,395; TwentyNewsgroups 0,536 frente a 0,517; SciFact 0,791 frente a 0,784; Banking77 0,772 frente a 0,812; Emotion 0,584 frente a 0,598. La media MTEB cubre SciFact, NFCorpus, STSBenchmark, STS12, Banking77, Emotion y TwentyNewsgroups.

Rendimiento: 95,5 items/s (aproximadamente 9.600 tokens/s) con tres clientes enviando 64 items por peticion sobre los 17.369 items de desarrollo, frente a 52,6 items/s de qwen3.8-27b-embedding-2 (1,8 veces mas rapido). El split de desarrollo tiene 2.808 consultas contra un pool de 14.561 documentos y procede de las fuentes de entrenamiento, por lo que no constituye un benchmark independiente. El panel de release usa 1.000 consultas tecnicas sinteticas sobre pasajes retenidos y cada consulta busca en unos 316 pasajes, de ahi las puntuaciones cercanas al techo.

## Requisitos de hardware

- El adaptador en si ocupa 24,5 MB, pero requiere cargar los pesos del modelo base Qwen4-35B-A3B en formato NInfer.
- VRAM estimada: el entrenamiento cupo en 24 GB (pico de 21,2 GiB) con expertos en 4/5 bits y pesos densos en 8 bits; la inferencia con KV `rk4v4` y contexto de 32.768 tokens deberia caber en el mismo perfil, aunque la model card no publica la cifra exacta de VRAM en servicio.
- GPU probada: RTX 4090 (24 GB). No se documentan resultados en A100, H100 ni otras GPU.
- Cabe en GPU de consumo de 24 GB; no hay datos para GPU de 16 GB o menos.
- Despliegue exclusivamente mediante NInfer-4090 (`ninfer-serve`), con `--kv-dtype rk4v4`, `--max-context 32768`, `--max-concurrency 3`, `--lora-dir` y `--lora-slots 2`. No es compatible con vLLM, llama.cpp, Ollama, TGI, PEFT, Transformers ni Sentence Transformers.
- Throughput medido: 95,5 items/s y aproximadamente 9.600 tokens/s en RTX 4090 con 3 clientes concurrentes. Latencia por peticion no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension maxima | Media MTEB | Items/s (RTX 4090) | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| qwen4-35b-a3b-embedding-1 | Adaptador sobre MoE de 35B (3B activos) | 2.048 | 0,676 | 95,5 | Apache 2.0 | `.ninfer` |
| qwen3.8-27b-embedding-2 | No disponible (modelo base de 27B) | 4.096 | 0,678 | 52,6 | No disponible | `.ninfer` |
| inkling-2-mini-embedding-1 | No disponible | 2.304 | 0,654 | No disponible | No disponible | `.ninfer` |
| Qwen3-Embedding-8B (profesor) | 8B | No disponible | 0,738 | No disponible | No disponible | No disponible |

La ventaja de qwen4-35b-a3b-embedding-1 frente a sus alternativas directas es el rendimiento por item (1,8 veces el de qwen3.8-27b-embedding-2) y la reutilizacion de pesos con el modelo de chat; su desventaja es una media MTEB ligeramente inferior y un ancho maximo menor.

## Limitaciones y advertencias

- Formato propietario `.ninfer`: inutilizable fuera de NInfer-4090. No hay conversion a safetensors ni GGUF documentada.
- El servidor rechaza adaptadores de otro modelo base; solo se pueden alojar adaptadores Qwen4 en el directorio `lora/qwen4-35b-a3b/`.
- Limite estricto de 8.192 tokens por item: los textos mas largos se rechazan, no se truncan, lo que obliga a trocear documentos en el cliente.
- Vectores de distintos adaptadores o anchos no son comparables entre si; hay que fijar adaptador y ancho en todo el indice.
- El split de desarrollo procede de las fuentes de entrenamiento y el panel de release usa consultas sinteticas con puntuaciones cercanas al techo, por lo que ninguno de los dos sustituye a una evaluacion independiente.
- Rendimiento inferior a qwen3.8-27b-embedding-2 en Banking77 (0,772 frente a 0,812) y Emotion (0,584 frente a 0,598), categorias de clasificacion especializada.
- Cobertura de idiomas no documentada; no se puede asumir calidad multilingue.
- Riesgo de alusion: la model card no documenta sesgos, evaluaciones de robustez ni comportamiento ante entradas adversarias.
- Sin descargas ni likes en el momento de la consulta y repositorio de 0,0 GB (solo contiene el archivo del adaptador); no hay evidencia de uso en produccion por terceros.
- La licencia Apache 2.0 del adaptador no cubre necesariamente los terminos del modelo base Qwen4-35B-A3B, que deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorninja2/qwen4-35b-a3b-embedding-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefacto NInfer del modelo base: https://huggingface.co/tensorninja2/Qwen4-35B-A3B-NInfer
- Runtime NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Contrato del endpoint de embeddings: https://github.com/tensorninja/ninfer-4090/blob/tensorninja/docs/serving.md#openai-embeddings
- Adaptador comparable qwen3.8-27b-embedding-2: https://huggingface.co/tensorninja2/qwen3.8-27b-embedding-2
