# Xylolabs/Qwen3.6-27B-GGUF

## Resumen

Xylolabs/Qwen3.6-27B-GGUF es una distribucion cuantizada en formato GGUF del modelo base Qwen/Qwen3.6-27B, publicada por el usuario Xylolabs. El paquete incluye tres niveles de cuantizacion (Q8_0, Q6_K y Q4_K_M) generados con llama.cpp y matrices de importancia (imatrix) propias, ademas de dos proyectores de vision opcionales (mmproj) en F16 y Q8_0 que permiten el procesamiento de imagenes junto al modelo de texto.

El objetivo del repositorio es facilitar el despliegue local del modelo de 26.895.998.464 parametros en hardware de consumo y estaciones de trabajo, con ficheros que van desde 16,817 GB (Q4_K_M) hasta 29,047 GB (Q8_0). El autor documenta la fidelidad de cada cuantizacion frente a los pesos de referencia en BF16 mediante divergencia KL sobre WikiText-2 y un conjunto held-out, lo que permite elegir el fichero segun el compromiso entre calidad y memoria disponible.

La relevancia actual del repositorio radica en que ofrece una via practica para ejecutar un modelo de ~27B con ventanas de contexto de hasta 256K en GPUs de una sola unidad (H100, H200, B200, B300) o en equipos con memoria unificada (Mac Studio M5, DGX Spark), manteniendo licencia Apache 2.0. El modelo base esta etiquetado para ingles y coreano, y el repositorio declara compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.6-27B; pesos distribuidos en GGUF para llama.cpp) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun hardware (32K en 24 GB, 128K en 48 GB, 256K en 80 GB o mas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (con imatrix); proyectores de vision en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores mmproj en GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen/Qwen3.6-27B en la informacion proporcionada: no se especifica si emplea transformer denso, MoE o alguna variante hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o las tecnicas de alineacion (RLHF, DPO) aplicadas. El repositorio de Xylolabs es exclusivamente una conversion y cuantizacion de los pesos originales, no un reentrenamiento.

La innovacion tecnica documentada por el autor se centra en el proceso de cuantizacion: se generan matrices de importancia (imatrix) especificas para Q4_K_M y otra matriz general para Q6_K y Q8_0, y se publican metricas de fidelidad frente a los pesos BF16 de referencia. La model card menciona que el fichero Q4_K_M no incluye capa MTP, y que los proyectores de vision son opcionales y se cargan mediante el parametro `--mmproj` de llama.cpp. Se recomienda usar una build concreta de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8) o posterior.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun la pipeline declarada (text-generation).
- Procesamiento de imagenes mediante los proyectores de vision opcionales mmproj (F16 o Q8_0), usando los ficheros Q8_0 o Q6_K.
- Soporte de modo razonamiento: la model card muestra el flag `--reasoning off` en el ejemplo de llama-cli, lo que indica la existencia de un modo de razonamiento conmutables (etiquetas think).
- Compatibilidad con plantillas Jinja mediante `--jinja` en llama.cpp.
- Capacidades multilingues limitadas a ingles y coreano segun las etiquetas del repositorio.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, audio ni otras modalidades adicionales.

## Casos de uso

- Despliegue local en estacion de trabajo con RTX 4090 o RTX 3090: usar el fichero Q4_K_M (16,8 GB) con contexto de 32K permite ejecutar el modelo integramente en GPU de 24 GB para asistentes de codigo o analisis de documentos.
- Procesamiento de documentos largos en servidor: con Q8_0 (29,0 GB) en una H100 de 80 GB se puede aprovechar una ventana de 256K tokens para resumir o consultar contratos, informes o bases de conocimiento extensas.
- Analisis de imagenes y texto combinados: cargando el modelo Q6_K o Q8_0 junto al proyector mmproj-Qwen3.6-27B-Q8_0 se pueden describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en un flujo local.
- Asistente conversacional multilingue ingles-coreano: el modelo base declara soporte para ambos idiomas, adecuado para atencion al cliente o soporte interno en organizaciones con operaciones en Corea.
- Inferencia en hardware con memoria unificada: en Mac Studio M5 Max/Ultra o DGX Spark se puede ejecutar Q8_0 con contexto completo de 256K sin GPU dedicada, util para prototipado e investigacion.
- Generacion de codigo y razonamiento asistido en local: el modo de razonamiento conmutable permite alternar entre respuestas rapidas y cadenas de razonamiento mas largas para tareas de depuracion o explicacion de algoritmos.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a un equipo medir el impacto de bajar de Q8_0 a Q4_K_M antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Si se documentan metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,003514 | 98,667% | 0,000964 | 98,784% |
| Q6_K | 22,431 GB | 0,005024 | 97,873% | 0,002893 | 97,833% |
| Q4_K_M | 16,817 GB | 0,015047 | 95,569% | 0,019468 | 95,510% |

El autor indica que el fichero Q4_K_M fue reemplazado el 2026-12-02, mejorando su KL en WikiText-2 de 0,035809 a 0,015047 y en held-out de 0,032999 a 0,019468. No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,8 GB (Q4_K_M), 22,4 GB (Q6_K) y 29,0 GB (Q8_0) solo para los pesos; hay que anadir el espacio de cache KV segun contexto.
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y contexto de 32K; RTX 5090 (32 GB) con Q6_K y contexto de 32K.
- GPU profesional: RTX 6000 Ada o 2 x 24 GB (48 GB) con Q8_0 y contexto de 128K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB) o H200 (141 GB) con Q8_0 y contexto de 256K.
- Aceleradores de gran memoria: B200 (192 GB) y B300 (288 GB) con Q8_0 y contexto de 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256 GB o 512 GB) con Q8_0 y contexto de 256K.
- Opciones de despliegue: llama.cpp (build recomendada en la model card o posterior), con soporte de `--jinja` y `--mmproj` para vision; el repositorio declara compatibilidad con endpoints, pero no se detallan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Qwen/Qwen3.6-27B en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable. La model card menciona ficheros de cuantizacion alternativos de AtomicChat, bartowski, batiai y mradermacher i1, que constituyen la comparativa natural dentro del ecosistema GGUF.

| Modelo / distribucion | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-GGUF | ~26,9B | hasta 256K | Apache 2.0 | GGUF (Q4_K_M, Q6_K, Q8_0) + mmproj | Incluye imatrix y metricas KL publicadas |
| Cuantizaciones de bartowski del mismo base | ~26,9B | segun configuracion | Apache 2.0 (heredada) | GGUF | Mencionadas en BENCHMARKS.md; sin datos en esta ficha |
| Cuantizaciones de mradermacher i1 del mismo base | ~26,9B | segun configuracion | Apache 2.0 (heredada) | GGUF | Mencionadas en BENCHMARKS.md; sin datos en esta ficha |
| Qwen/Qwen3.6-27B (original) | ~26,9B | no disponible | Apache 2.0 | safetensors (BF16) | Pesos de referencia |

## Limitaciones y advertencias

- Solo se declaran idiomas ingles y coreano; el rendimiento en castellano no esta garantizado ni documentado.
- No se han publicado evaluaciones de sesgo, toxicidad o alucinacion para este modelo ni para el base en la informacion disponible.
- Las metricas publicadas miden fidelidad de cuantizacion (KL y top-1), no calidad de tareas; un KL bajo no garantiza buen rendimiento en razonamiento o codigo.
- Q4_K_M presenta una perdida de fidelidad notablemente mayor que Q6_K y Q8_0 (KL 0,015 frente a 0,005 y 0,0035), lo que puede afectar a tareas sensibles.
- El fichero Q4_K_M no incluye capa MTP, segun la model card, lo que puede limitar funciones asociadas a esa capa.
- La vision requiere cargar un proyector mmproj adicional y usar Q8_0 o Q6_K; no se documenta su calidad ni sus limitaciones.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3.6-27B y citar adecuadamente a ambos autores.
- El repositorio tiene 0 likes y ~4.944 descargas en el momento de la consulta; conviene validar la build de llama.cpp indicada para evitar incompatibilidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Build de llama.cpp recomendada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo del autor: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF/blob/main/LICENSE
