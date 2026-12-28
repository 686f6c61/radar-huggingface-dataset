# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_M

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_M es una cuantizacion GGUF de precision mixta en formato UD-IQ1_M de un modelo multimodal de DeepSeek (familia DeepSeek-V4.1-Flash-1214) sometido a un proceso de "uncensoring" por el autor xiaobaiyuan666 (XBY) y posteriormente cuantizado en GGUF, con una variante intermedia de Unsloth. El repositorio redistribuye los pesos en cinco shards GGUF acompanados de un proyector visual en BF16 (mmproj-BF16.gguf), con un total de 251.70 GB (234.41 GiB) en disco.

El modelo declara 748.494.643.824 parametros segun los metadatos del Hub y una pipeline de image-text-to-text, lo que indica capacidad de entrada de imagen y texto con salida de texto. El objetivo de esta publicacion concreta es ofrecer una version ejecutable en CPU o en hardware con memoria muy limitada mediante una cuantizacion agresiva de 1 bit (IQ1_M), manteniendo los expertos y el proyector visual en mayor precision.

Es relevante ahora porque demuestra que modelos de ~748B pueden servirse en un solo nodo de CPU (benchmark publicado sobre AMD EPYC 9575F con 16 hilos) a ~10 tokens/s con 16.384 tokens de contexto configurado, algo impracticable con pesos BF16. La licencia declarada es MIT, aunque la procedencia incluye pesos derivados de DeepSeek y de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y tabla Engram; el model card menciona "expertos", "shared-expert" y proyector visual, sin detallar la arquitectura completa |
| Parametros totales | 748.494.643.824 (~748,5 B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en la configuracion de benchmark publicada; maxima nativa no disponible |
| Tipos de cuantizacion | GGUF UD-IQ1_M (precision mixta); expertos en IQ1_M, tabla Engram en IQ4_NL, 54 proyecciones XBY (27 proyecciones de salida de atencion y 27 proyecciones down de shared-expert, capas 10-36) en Q8_0, proyector visual en BF16 |
| Idiomas soportados | no disponible (la model card incluye pruebas en chino e ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (5 shards) + mmproj-BF16.gguf para vision; el modelo base intermedio esta en safetensors/GGUF |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo de la familia DeepSeek-V4.1-Flash-1214 con arquitectura de mezcla de expertos, atencion estandar y un componente adicional denominado Engram (tabla de embeddings o memoria) que en esta cuantizacion se conserva en IQ4_NL. El repositorio incluye un proyector visual en BF16, lo que confirma la modalidad image-text-to-text. No se especifican el numero de capas, la dimension oculta, el numero de expertos ni los parametros activos por token.

El pipeline de generacion de estos pesos es: DeepSeek-V4.1-Flash-1214 (original) -> xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored (modificacion de comportamiento, "uncensored") -> unsloth/DeepSeek-V4.1-Flash-1214-GGUF (cuantizacion UD-IQ1_M base) -> este repositorio, que reempaqueta los splits 2-4 para integrar las 54 proyecciones XBY en Q8_0 y reutiliza byte a byte el shard 5 (Engram + vision) de la variante UD-IQ1_S. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`, plantilla Jinja habilitada con `--jinja`).
- Entrada multimodal imagen-texto: el repositorio incluye `mmproj-BF16.gguf` y la pipeline es `image-text-to-text`; las pruebas smoke incluyen reconocimiento de imagenes de color solido.
- Razonamiento aritmetico y extraccion de texto en chino segun las pruebas smoke declaradas (5 de 5 superadas: aritmetica, extraccion en chino, recuperacion de texto corto, parametros de herramientas y reconocimiento de imagen de color solido).
- Soporte de tool calling / function calling: la prueba smoke de "parametros de herramientas" fue superada, y el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Contexto configurado de 16.384 tokens en el benchmark oficial del repositorio.
- Capacidad multilingue: no disponible formalmente; las pruebas publicadas cubren chino e ingles.
- Variante "uncensored": se declara como reduccion de rechazos, pero la propia model card advierte que los rechazos, errores y contenido inseguro siguen siendo posibles.

## Casos de uso

- Inferencia en CPU de un modelo de ~748B: el benchmark publicado sobre AMD EPYC 9575F con 16 hilos y llama.cpp b13304 alcanza ~10,12 tokens/s con 16.384 tokens de contexto, lo que permite servir el modelo en servidores sin GPU o con GPU muy limitada.
- Analisis de documentos e imagenes en entornos con presupuesto reducido: la combinacion de entrada image-text-to-text (proyector BF16) y cuantizacion IQ1_M permite procesar capturas, diagramas o paginas escaneadas junto a texto en un solo nodo.
- Asistente conversacional local en estaciones de trabajo con 256 GB de RAM: el modelo ocupa 234,41 GiB en disco, por lo que cabe en un servidor con RAM suficiente y se ejecuta con `llama-server` en modo single-slot.
- Evaluacion de tecnicas de cuantizacion extrema: el repositorio documenta la precision de cada tenso (IQ1_M, IQ4_NL, Q8_0, BF16) y los checksums SHA256, lo que lo convierte en una referencia util para estudiar el impacto de IQ1_M en modelos MoE grandes.
- Integracion en pipelines de compatibles con endpoints: el tag `endpoints_compatible` y la plantilla Jinja permiten exponer el modelo mediante una API compatible con OpenAI y consumirlo desde orquestadores de agentes.
- Pruebas de tool calling con parametros estructurados: la prueba smoke de parametros de herramientas superada indica que el modelo puede emitir llamadas a funciones con argumentos, util en flujos de automatizacion que requieran invocar APIs locales.
- Investigacion sobre comportamiento "uncensored": util para estudiar tasas de rechazo y seguridad en modelos abiertos, aunque la model card advierte que no se midio la tasa de rechazo.

## Benchmarks y rendimiento

El repositorio publica un benchmark de CPU (AMD EPYC 9575F, 16 hilos, Linux, llama.cpp b13304, 1 slot, 16.384 tokens de contexto). Cada ejecucion genera 64 tokens con un prompt de conteo:

| Metrica | Resultado |
|---|---|
| Tokens por segundo (mediana de 3, single stream) | 10,12 tok/s |
| Tiempo hasta el primer evento no vacio | 1.195,67 ms |
| Tokens por segundo estimados tras el primer evento | 12,26 tok/s |
| Ejecuciones individuales | 10,116 / 10,147 / 1,526 tok/s (la tercera incluye una pausa de ~35 s del contenedor de test, retenida en la mediana) |
| Pruebas smoke superadas | 5 de 5 (aritmetica, extraccion en chino, recuperacion de texto corto, parametros de herramientas, imagen de color solido) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte explicitamente que las pruebas no miden capacidad de programacion, precision en contexto largo, throughput concurrente ni tasa de rechazo.

## Requisitos de hardware

- VRAM/RAM: los pesos ocupan 251,70 GB en disco (234,41 GiB) para los 5 shards GGUF mas el proyector BF16; en ejecucion se necesita memoria equivalente mas el overhead de contexto KV de 16.384 tokens.
- GPU recomendadas: no hay datos publicados de GPU; por tamano, un unico A100/H100 de 80 GB no es suficiente. Se requeririan configuraciones multi-GPU (por ejemplo 4x H100 80 GB o superior) o descarga de capas a RAM.
- Cabida en consumer GPU: no; ni siquiera una RTX 4090 (24 GB) ni una RTX 5090 (32 GB) pueden cargar el modelo completo. Es posible ejecutar en RAM de sistema con offload total a CPU (`-ngl 0 --device none`), como hace el benchmark publicado.
- Opciones de despliegue: llama.cpp (llama-server, build b13304 o superior con soporte para `deepseek_v41`), Hugging Face CLI para descarga; vLLM, Ollama y TGI no aparecen en la documentacion disponible.
- Latencia y throughput: ~10,12 tok/s en single stream en AMD EPYC 9575F con 16 hilos y 16.384 tokens de contexto; primer evento no vacio en 1.195,67 ms; ~12,26 tok/s estimados tras el primer evento.
- El comando de arranque publicado usa `CUDA_VISIBLE_DEVICES="" -ngl 0 --device none --no-mmproj-offload -t 16 -tb 16 -c 16384 -np 1 --no-warmup --offline --jinja --no-cache-prompt --no-context-shift --no-webui`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_M (este) | 748,5 B (total) | 16.384 configurado | ~10,12 tok/s CPU (EPYC 9575F, 16 hilos) | MIT | Hugging Face, 21 descargas, 5 shards GGUF + mmproj BF16 |
| xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_S | 748,5 B (base) | no disponible | no disponible | MIT | Hugging Face; comparte shard 5 (Engram + vision) con esta version |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | 748,5 B (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face; origen de la cuantizacion UD-IQ1_M |
| xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face; variante sin cuantizar de la que derivan las proyecciones XBY |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face; modelo original de DeepSeek |

No hay datos de benchmarks comparativos entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion IQ1_M es extremadamente agresiva (1 bit); degrada la precision en razonamiento, codigo y contexto largo. El autor senala que las pruebas smoke no miden estas capacidades.
- La model card advierte de que la etiqueta "uncensored" es un nombre de version: los rechazos, errores y contenido inseguro siguen siendo posibles.
- No se ha medido la tasa de rechazo, ni el rendimiento en codigo, ni en contexto largo, ni en concurrencia.
- El benchmark de CPU incluye una tercera ejecucion anomala de 1,526 tok/s por una pausa del contenedor de ~35 s; la mediana de 10,12 tok/s hay que interpretarla con esa cautela.
- El contexto probado (16.384) es inferior a las ventanas habituales de modelos frontera; no se documenta la longitud maxima nativa.
- La procedencia de los pesos combina DeepSeek, una modificacion "uncensored" de xiaobaiyuan666 y Unsloth; la licencia MIT es la declarada en este repositorio, pero deben revisarse las condiciones de los modelos base antes de uso comercial.
- El tamaño (251,70 GB) exige hardware de servidor con RAM muy elevada; no es desplegable en una unica GPU consumer.
- El repo tiene 0 likes y 21 descargas, sin validacion comunitaria extensa.
- La model card esta en chino e ingles; no hay version en castellano.
- Es necesario descargar los 5 shards y el mmproj y verificar los SHA256: la reutilizacion del shard 5 de la variante UD-IQ1_S solo es valida si coincide byte a byte.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_M
- Checksums SHA256: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_M/blob/main/SHA256SUMS
- Licencia MIT: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_M/blob/main/LICENSE
- Informe de rendimiento (benchmarks/report.md): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_M/blob/main/benchmarks/report.md
- Muestras de resultados (benchmarks/results.json): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_M/blob/main/benchmarks/results.json
- Manifiesto de construccion (benchmarks/iqm.built.json): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_M/blob/main/benchmarks/iqm.built.json
- Variante UD-IQ1_S referenciada: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_S
- Modelo base original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version sin cuantizar de xiaobaiyuan666: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/tree/235ae66309a0371858760a95bf97a6f946a053df
- Cuantizacion de Unsloth (UD-IQ1_M): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f/UD-IQ1_M
