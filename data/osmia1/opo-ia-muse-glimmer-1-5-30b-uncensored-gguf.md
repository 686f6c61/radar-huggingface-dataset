# OSMIA1/OPO-IA-Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

OPO-IA-Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantizacion en formato GGUF de un modelo multimodal (pipeline image-text-to-text) de aproximadamente 27.850 millones de parametros, derivado de `meta-models/Muse-Glimmer-1.5-30B` mediante una edicion de direccion de rechazo (*abliteration*) y publicado por OSMIA1 como re-subida del trabajo original de AtomicChat. El modelo incorpora una edicion de la direccion de rechazo calculada en la fila residual 32 a partir de prompts daninos e inofensivos en ingles, aplicada con fuerza 1.1 a todos los escritores, lo que elimina los rechazos en los niveles de esfuerzo de razonamiento `low` y `xhigh` segun la model card, manteniendo el MMLU del modelo original.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: un modelo de ~28B con capacidad de vision, una modificacion de alineacion para eliminar rechazos y un conjunto completo de cuantizaciones GGUF (desde Q8_0 de 29,61 GB hasta IQ2_XXS de 7,96 GB) con matrices de importancia (*imatrix*) para los niveles bajos, lo que permite ejecutarlo en llama.cpp y en equipos de consumo. La model card incluye datos de rendimiento por cuantizacion (acuerdo top-1, divergencia KL, tokens/s de prompt y generacion) que facilitan la eleccion de fichero. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer multimodal image-text-to-text; detalles de atencion y capas no publicados) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS; proyector de vision BF16 (3,85 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA rank-1 adicional |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B`: no se especifica si emplea atencion completa, atencion lineal, mezcla de expertos o una arquitectura hibrida, ni el numero de capas, cabezas o dimensiones ocultas. Si se conoce que el pipeline es `image-text-to-text`, que requiere un proyector de vision en BF16 de 3,85 GB para procesar imagenes en CUDA, y que el modelo admite niveles de esfuerzo de razonamiento (`low`, `xhigh`, denominado *Extra High* en Atomic Chat), lo que sugiere un modo de razonamiento configurable con etiquetas think.

En cuanto al entrenamiento, no se publican datos sobre el numero de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO en el modelo base. La innovacion tecnica documentada corresponde a la modificacion de alineacion: la build actualizada del 19 de diciembre de 2026 extrae la direccion de rechazo en la fila residual 32 usando prompts daninos e inofensivos en ingles y la aplica de forma identica a todos los escritores con fuerza 1.1; la primera build usaba direcciones por capa con fuerza 1.0 y seguia rechazando en esfuerzo `xhigh`. La edicion esta horneada en todos los ficheros cuantizados, y los ficheros IQ de baja precision y Q2_K comparten la misma matriz de importancia que los ficheros estandar. Tambien se ofrece un adaptador LoRA rank-1 para los GGUF estandar, y la model card menciona soporte de decodificacion especulativa (`speculative-decoding`, `dflash2`).

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de chat atomico (`atomic-chat`).
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante proyector de vision BF16 en CUDA.
- Razonamiento configurable por niveles de esfuerzo (`low`, `xhigh`), con etiquetas think.
- Eliminacion de rechazos (*uncensored* / *abliteration*): segun la model card, no rechaza ninguno de los prompts de prueba retenidos en `low` ni en `xhigh`.
- Capacidad multimodal: entrada de imagen y texto, salida de texto.
- Decodificacion especulativa soportada en llama.cpp (tags `speculative-decoding`, `dflash2`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los prompts de la edicion de rechazo son en ingles.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede gestionar dialogos multi-turno en llama.cpp o Atomic Chat, con la ventaja de que la edicion de rechazo elimina las negativas en los prompts de prueba, lo que resulta util en investigacion sobre alineacion y en aplicaciones donde los rechazos del modelo base son un obstaculo.
- Analisis de imagenes en local: con el proyector de vision BF16 (3,85 GB) y una GPU CUDA, el modelo puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas, todo sin salida a servicios externos.
- Evaluacion de tecnicas de abliteration: los datos de acuerdo top-1 y divergencia KL por cuantizacion permiten comparar el efecto de la edicion de rechazo frente al modelo base en tareas de MMLU, sirviendo como banco de pruebas para estudiar el compromiso entre supresion de rechazos y degradacion de capacidad.
- Despliegue en equipos de consumo: las cuantizaciones IQ2_XXS (7,96 GB) e IQ2_XS (8,71 GB) caben en GPUs de 8-12 GB de VRAM, permitiendo ejecutar un modelo de ~28B con vision en portatiles o estaciones con RTX 3060/4060, a costa de una caida de acuerdo top-1 hasta el 75,7% en IQ2_XXS.
- Generacion de codigo y texto tecnico en local: con Q4_K_M (16,94 GB, 94,75% de acuerdo top-1) o IQ4_XS (15,22 GB, 94,91%), el modelo ofrece un equilibrio razonable de calidad y velocidad (69,3 y 81,7 tokens/s de generacion respectivamente) para asistencia de programacion offline.
- Prototipado de pipelines multimodales con decodificacion especulativa: el soporte de `speculative-decoding` y `dflash2` en llama.cpp permite medir ganancias de throughput en entornos de investigacion con modelos de ~28B y entrada de imagen.
- Servicio de chat sin censura para nichos editoriales o creativos: la ausencia de rechazos en los prompts de prueba lo hace adecuado para escritura creativa o generacion de contenido donde el modelo base se niega, siempre que el operador asuma la responsabilidad legal y etica del contenido generado.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) con numeros concretos; solo afirma que la edicion de rechazo "mantiene el MMLU del modelo original" sin cifra. Los unicos datos cuantitativos disponibles son metricas de fidelidad de cuantizacion y throughput en llama.cpp:

| GGUF | GB en disco | Acuerdo top-1 | Divergencia KL media | Prompt tok/s | Generacion tok/s |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,61 | 96,896% | 0,00821 | 2648,7 | 53,1 |
| Q6_K | 22,87 | 96,848% | 0,00944 | 1961,1 | 57,8 |
| Q5_K_M | 19,81 | 96,084% | 0,01283 | 2167,7 | 60,6 |
| Q4_K_M | 16,94 | 94,752% | 0,02527 | 2256,0 | 69,3 |
| IQ4_XS | 15,22 | 94,911% | 0,02357 | 2693,9 | 81,7 |
| Q3_K_M | 13,68 | 91,147% | 0,06522 | 2025,1 | 76,5 |
| IQ3_S | 12,52 | 92,064% | 0,05725 | 2182,3 | 63,6 |
| IQ3_XXS | 11,14 | 89,974% | 0,08991 | 2224,4 | 71,1 |
| Q2_K | 10,69 | 86,516% | 0,16359 | 1501,3 | 94,6 |
| IQ2_M | 9,85 | 86,064% | 0,17517 | 1791,0 | 70,5 |
| IQ2_S | 9,13 | 82,979% | 0,25937 | 1790,8 | 72,1 |
| IQ2_XS | 8,71 | 81,171% | 0,31001 | 1848,4 | 74,6 |
| IQ2_XXS | 7,96 | 75,721% | 0,49812 | 2394,3 | 81,1 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~8 GB (IQ2_XXS, 7,96 GB en disco) y ~30 GB (Q8_0, 29,61 GB), mas overhead de contexto KV-cache no cuantificado; para vision en CUDA, anadir 3,85 GB del proyector BF16.
- GPU recomendadas: para Q8_0 o Q6_K, A100 40/80 GB, H100 80 GB o RTX 4090 24 GB con offload parcial; para Q4_K_M (16,94 GB) o IQ4_XS (15,22 GB), RTX 4090 24 GB, RTX 4080 16 GB o A6000 48 GB con margen; para IQ3/IQ2, RTX 3090 24 GB, RTX 4070 Ti 16 GB o RTX 4060 Ti 16 GB.
- Cabe en GPU de consumo: si, desde IQ2_XXS (7,96 GB) en GPUs de 8 GB, aunque con degradacion notable (75,7% de acuerdo top-1); el punto dulce en consumo es IQ4_XS (15,22 GB) o Q4_K_M (16,94 GB) en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de decodificacion especulativa `dflash2`), Atomic Chat (cliente recomendado por el autor), y Ollama si se importa el GGUF; vLLM y TGI no soportan GGUF de forma nativa y requeririan los pesos originales en safetensors.
- Latencia y throughput estimados: segun la tabla de la model card, la generacion va de 53,1 tok/s (Q8_0) a 94,6 tok/s (Q2_K), y el prompt de 1501,3 tok/s (Q2_K) a 2693,9 tok/s (IQ4_XS); estas cifras corresponden al hardware de prueba del autor, no especificado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tarea del modelo base ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales. Los modelos comparables de ~27-32B con licencia permisiva y cuantizacion GGUF disponibles en el ecosistema serian, entre otros, Qwen2.5-32B-Instruct (32B, Apache 2.0, contexto 128K, sin vision) y Gemma 2 27B (27B, licencia Gemma, contexto 8K, sin vision); sin embargo, no se han proporcionado sus cifras en esta busqueda y no se inventan.

| Modelo | Parametros | Contexto | Vision | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Uncensored (este) | ~27,85B | no disponible | si (proyector BF16) | Apache 2.0 | si (13 cuantizaciones) |
| Muse-Glimmer-1.5-30B (base) | ~27,85B | no disponible | si | Apache 2.0 | si (release estandar) |
| Alternativas ~27-32B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La edicion de rechazo (*abliteration*) elimina deliberadamente las negativas de seguridad del modelo base; en produccion esto implica que el modelo puede generar contenido danino, ilegal o sesgado sin filtro, y el operador asume la responsabilidad legal y etica.
- La model card solo verifica la ausencia de rechazos en "prompts de prueba retenidos" en `low` y `xhigh`; no hay garantia de que el comportamiento se mantenga en todos los dominios ni en otros idiomas distintos del ingles.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion; el modelo base tampoco documenta datos al respecto en la informacion disponible.
- La cuantizacion de baja precision degrada la calidad de forma medible: IQ2_XXS cae al 75,7% de acuerdo top-1 y 0,498 de divergencia KL, lo que en la practica supone perdida de coherencia y mayor propension a errores; no se recomienda por debajo de IQ3_S para uso serio.
- La edicion de rechazo se calculo con prompts en ingles; su eficacia en castellano u otros idiomas no esta verificada.
- No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni el soporte de tool calling, lo que limita la planificacion de despliegues que dependan de estas capacidades.
- El repositorio ocupa 214,8 GB por incluir todas las cuantizaciones; conviene descargar un unico fichero GGUF.
- La licencia Apache 2.0 se hereda del modelo base, pero la modificacion de alineacion puede entrar en conflicto con las politicas de uso aceptable del modelo original; conviene revisar los terminos de `meta-models/Muse-Glimmer-1.5-30B` antes de un uso comercial.
- El modelo es una re-subida de terceros (OSMIA1) del trabajo de AtomicChat; la trazabilidad y el soporte dependen del repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Repositorio original de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- GGUF estandar (sin edicion de rechazo): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Atomic Chat (cliente): https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- API de AI/ML: https://aimlapi.com/lp/muse-glimmer-1-5-30b-uncensored
- Discord del autor: https://discord.gg/hKrYsatX9X
