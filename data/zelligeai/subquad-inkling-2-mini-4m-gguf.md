# ZelligeAI/SubQuad-Inkling-2-Mini-4M-GGUF

## Resumen

SubQuad-Inkling-2-Mini-4M-GGUF es la distribucion en formato GGUF del modelo SubQuad-Inkling-2-Mini-4M, publicado por ZelligeAI. Se trata de un fine-tune entrenado con una ventana de contexto de 4 millones de tokens (4.000.000) sobre el modelo base Inkling-2-Mini, orientado a tareas de agentes de programacion y recuperacion de informacion en contextos masivos. El modelo completo tiene 26.070.390.272 parametros (aproximadamente 26.070 millones).

El repositorio recoge conversiones para `llama.cpp` en cinco cuantizaciones con diseno Unsloth (Q3_K_XL, IQ4_XS, Q4_K_M, Q4_K_XL y Q8_K_XL), un volcado BF16 dividido en dos ficheros y el proyector de vision en F16. La relevancia practica radica en que permite ejecutar un modelo de 26.000 millones de parametros con ventana nominal de 4M tokens en `llama.cpp` en una sola GPU, si bien con atencion global densa: el motor de atencion dispersa basado en indexador destilado (plugin de vLLM) todavia no esta integrado en `llama.cpp`.

El modelo se publica bajo licencia Apache-2.0, solo soporta ingles y esta pensado para despliegues conversacionales y de generacion de texto con soporte de entrada de imagen mediante el proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle iterativo (`inkling2_loop`) y granularidad Mixture-of-Experts con expertos enrutados almacenados de forma nativa en NVFP4; 24 capas, de las cuales 20 usan ventana deslizante fija de 1.024 tokens y 4 son globales |
| Parametros totales | 26.070.390.272 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.000.000 tokens (entrenado); longitud efectiva limitada en `llama.cpp` por la VRAM disponible al usar atencion densa |
| Tipos de cuantizacion | Q3_K_XL (13,63 GB), IQ4_XS (15,73 GB), Q4_K_M (16,61 GB), Q4_K_XL (17,63 GB), Q8_K_XL (22,92 GB), BF16 (split en dos partes: 45,01 GB + 7,22 GB); imatrix de `ggml-org/Inkling-2-Mini-GGUF` |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con `llama.cpp` `b12611+`, commit `fd36a77` / `b13735`); proyector de vision en GGUF F16 (`mmproj`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Inkling-2-Mini, una pila de 24 capas con un controlador de bucle de 144 pesos separado y un conjunto de expertos enrutados. En las capas 0 a 19 los expertos enrutados se almacenan de forma nativa en 4 bits NVFP4 (40 tensores en total), lo que explica que el layout de cuantizacion no incluya variantes Q5_K_XL ni Q6_K_XL. Las 20 capas de atencion con ventana deslizante de 1.024 tokens limitan el coste real de contexto largo, ya que solo las 4 capas globales escalan con la longitud total.

El fine-tune ha sido entrenado para una ventana de 4.000.000 tokens y se distribuye con un indexador destilado de 8,5 MB (`distilled_indexer_s2_v2.pt`) junto con un plugin de atencion dispersa (`subq_s2_plugin`) para vLLM en CUDA y ROCm. Este motor es el que permite la atencion subcuadratica descrita en el paper; en el repositorio GGUF, esa atencion dispersa no esta disponible y se ejecuta atencion global densa. La conversion a GGUF se realizo con `llama.cpp` y preserva los tokens NVFP4 nativos en IQ4_XS, Q4_K_M, Q4_K_XL y Q8_K_XL (en Q3_K_XL se mantienen 32 tensores NVFP4 y se recuantizan 8). Los datos exactos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (`conversational`).
- Razonamiento de contexto largo orientado a recuperacion de informacion en ventanas de hasta 4.000.000 de tokens (entrenamiento), con la salvedad del limite de VRAM en `llama.cpp`.
- Uso como agente de programacion (`coding-agent`), con soporte de tool calling y flujos de varios pasos.
- Entrada de imagenes mediante el proyector de vision F16 (`mmproj-SubQuad-Inkling-2-Mini-4M-F16.gguf`).
- Ejecucion local en `llama.cpp` con compatibilidad con endpoints OpenAI (`--jinja`, `llama-server`) y soporte de offload de KV a RAM de host y NVMe mediante BasinKV v0.2.1 en CUDA y HIP.
- Capacidad de razonamiento con bucle iterativo (`inkling2_loop`) y controlador de bucle de 144 pesos.
- Idiomas: solo ingles.

## Casos de uso

- Analisis de repositorios de codigo completos: con una ventana entrenada de 4M tokens, el modelo puede ingerir arboles de codigo extensos, historiales de commits y documentacion en una sola pasada para localizar dependencias y proponer refactorizaciones.
- Agentes de programacion multi-paso: el soporte de tool calling y de bucle permite orquestar llamadas a herramientas (ejecucion de tests, lectura de ficheros, parches) en pipelines de integracion continua.
- Revision de trazas y registros de produccion: util en depuracion de incidentes donde los logs superan la ventana habitual de 128k-1M tokens, manteniendo 4 capas globales para coherencia a largo plazo.
- Recuperacion de informacion en corpus largos: preguntas y respuestas sobre libros tecnicos, normativa o bases de conocimiento en ingles sin troceado agresivo.
- Asistentes de documentacion tecnica: generacion de guias, resumenes y changelogs a partir de historiales largos, con salida compatible con `llama-server` como endpoint tipo OpenAI.
- Analisis de documentos con imagenes: el proyector F16 permite procesar diagramas de arquitectura, capturas de interfaz o figuras tecnicas junto a texto extenso.
- Despliegue en GPU unica con offload: mediante BasinKV se puede descargar el cache KV a RAM de host o NVMe, lo que hace viable mantener contextos muy largos en tarjetas con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios del repositorio GGUF en la informacion disponible. La model card indica explicitamente que las metricas de recuperacion a 4M tokens y de programacion del paper y de la model card principal se midieron sobre el checkpoint BF16/NVFP4 en vLLM y en un motor Triton propio, no sobre estos ficheros GGUF. Las cinco cuantizaciones y el BF16 dividido unicamente pasaron una prueba de generacion en CPU con `llama-cli` en el commit `fd36a77`, que verifica la carga y la coherencia de la salida, no la calidad frente a benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 13,63 GB con Q3_K_XL, 15,73 GB con IQ4_XS, 16,61 GB con Q4_K_M, 17,63 GB con Q4_K_XL, 22,92 GB con Q8_K_XL y aproximadamente 52,2 GB en BF16. A estos valores hay que sumar el cache KV, que crece solo en las 4 capas globales.
- El proyector de vision suma 0,64 GB.
- GPU recomendadas: segun el tamano de pesos, una RTX 4090 (24 GB) puede alojar Q4_K_XL o Q8_K_XL con contexto moderado; A100 40GB/80GB y H100 son adecuadas para contextos mucho mayores y para el plugin de vLLM con atencion dispersa.
- Cabe en GPU de consumo: si, en modelos con 24 GB de VRAM o mas usando cuantizaciones Q4/Q8 y contexto limitado; las cuantizaciones de 13-16 GB caben incluso en tarjetas de 16-20 GB.
- El contexto maximo en `llama.cpp` debe ajustarse con `-c` segun la VRAM disponible (la model card ejemplifica `-c 65536` con Q4_K_XL).
- Opciones de despliegue: `llama.cpp` (`b12611+`) con `llama-server` y `--jinja`, `llama-cli`; vLLM con el plugin `subq_s2_plugin` y el checkpoint principal (no en formato GGUF); BasinKV v0.2.1 para offload de KV en CUDA y HIP; Ollama y TGI no aparecen mencionados en la informacion disponible.
- Latencia y throughput: no disponible.
- Ajustes recomendados en la model card: `--temp 1.0 --top-p 1.0 --top-k 0 --min-p 0.0`, `-ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| SubQuad-Inkling-2-Mini-4M-GGUF | 26.070.390.272 | 4.000.000 (entrenamiento); atencion densa en `llama.cpp` | Sin benchmarks publicados en el repo GGUF | Apache-2.0 | GGUF |
| SubQuad-Inkling-2-Mini-4M (principal) | 26.070.390.272 | 4.000.000 con atencion dispersa en vLLM | Metricas de recuperacion y codigo en el paper | Apache-2.0 | Safetensors (no especificado) y plugin vLLM |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | GGUF disponible en `ggml-org/Inkling-2-Mini-GGUF` |
| Unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF (`Mainline_Support`) |

No se han identificado en la informacion disponible otros modelos comparables de la misma familia o con ventana de 4M tokens.

## Limitaciones y advertencias

- Solo ingles: el modelo esta etiquetado con `en` y no declara soporte multilingue.
- En `llama.cpp` se ejecuta atencion global densa: no se aprovecha el motor de atencion dispersa subcuadratica, por lo que con contextos muy largos la VRAM y el tiempo de prefijado crecen en las 4 capas globales.
- Las cuantizaciones no han sido validadas con benchmarks; solo hay una comprobacion de humo en CPU. No se garantiza que la calidad de Q3_K_XL y Q4 equivalga al BF16/NVFP4 de referencia.
- La imatrix se calculo sobre el modelo base Inkling-2-Mini, no sobre este fine-tune de 4M, lo que puede degradar ligeramente las cuantizaciones bajas.
- Riesgo de alucinacion en tareas de recuperacion sobre ventanas de millones de tokens, agravado por la atencion densa en `llama.cpp` y sin metricas publicadas que lo cuantifiquen.
- El plugin de atencion dispersa (`subq_s2_plugin`) y el indexador destilado solo estan disponibles para vLLM en CUDA y ROCm; no existe integracion en `llama.cpp` a la fecha de la model card.
- El offload de KV con BasinKV solo esta soportado en CUDA y HIP, no en CPU pura.
- Aunque la licencia es Apache-2.0, se recomienda revisar las condiciones del modelo base (ZelligeAI/SubQuad-Inkling-2-Mini-4M) antes de un despliegue comercial.
- El repositorio ocupa 139,4 GB, por lo que el almacenamiento necesario para el conjunto completo de ficheros es elevado.

## Enlaces

- [Repositorio Hugging Face: ZelligeAI/SubQuad-Inkling-2-Mini-4M-GGUF](https://huggingface.co/ZelligeAI/SubQuad-Inkling-2-Mini-4M-GGUF)
- [Modelo base: ZelligeAI/SubQuad-Inkling-2-Mini-4M](https://huggingface.co/ZelligeAI/SubQuad-Inkling-2-Mini-4M)
- [Paper: SubQuad 4M: Subquadratic Attention to 4M Tokens on One GPU](https://zellige.ai/research/subquad-4m)
- [BasinKV v0.2.1 (offload de KV a host)](https://github.com/zellige-ai/basinkv/releases/tag/v0.2.1)
- [Repositorio BasinKV](https://github.com/zellige-ai/basinkv)
- [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
