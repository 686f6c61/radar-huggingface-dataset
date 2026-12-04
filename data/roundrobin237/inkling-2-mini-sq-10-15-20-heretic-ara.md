# RoundRobin237/Inkling-2-Mini-SQ-10-15-20-Heretic-ARA

## Resumen

Inkling-2-Mini SQ-10 / SQ-15 / SQ-20 Heretic ARA es un paquete de tres builds cuantizados del modelo multimodal Inkling-2-Mini de Thinking Machines Lab, publicados por el usuario RoundRobin237 bajo licencia Apache 2.0. Cada build corresponde a un perfil de precision distinto (SQ-10, SQ-15 y SQ-20) generado con el motor de cuantizacion Strata, que asigna codecs de distinta agresividad a los expertos enrutados de una arquitectura de mezcla de expertos (MoE) de 24 capas fisicas y 128 expertos por capa.

Sobre los pesos ya cuantizados se aplico un pase de supresion de rechazos mediante Heretic 2.1.0 con Arbitrary-Rank Ablation (ARA) de rango 16, que modifica unicamente la proyeccion de salida de atencion en las 24 capas fisicas. El resultado son ficheros nativos `.strata` que incluyen tokenizador, plantilla de chat y el decodificador especulativo DSpark, con tamanos de 10,48 GB, 14,35 GB y 19,35 GB respectivamente.

El interes practico del release es doble: por un lado ofrece tres puntos de operacion de compromiso tamano/calidad sobre el mismo modelo base; por otro, el autor documenta con detalle el proceso de recuperacion de la asignacion de precision a partir de los manifiestos publicos de Strata, lo que convierte la model card en una referencia tecnica sobre cuantizacion MoE por experto y por proyeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente (tag `inkling2_loop`), 24 capas fisicas, 128 expertos enrutados por capa, decodificador especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SQ-10: S2_K, S3_K y SF4; SQ-15: S3_K, S4_K, S5_K y SF4; SQ-20: SF4 y MX8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (nativo, con secciones y hashes SHA-256); safetensors intermedios durante calibracion |

Detalle adicional por perfil:

| Perfil | Tamano (GB decimales) | Formatos de expertos enrutados |
|---|---:|---|
| SQ-10 | 10,48 | S2_K, S3_K, SF4 |
| SQ-15 | 14,35 | S3_K, S4_K, S5_K, SF4 |
| SQ-20 | 19,35 | SF4, MX8 |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines Lab, un transformer de mezcla de expertos con paso recurrente (el tag `inkling2_loop` sugiere reutilizacion de capas en varios pases). El checkpoint oficial emplea NVFP4 en los expertos enrutados de las capas fisicas 0-19 y MXFP8 en las capas 20-23, e incorpora pesos `mtp.safetensors` para el decodificador especulativo DSpark. La estructura descrita en la model card incluye 646 tensores de tronco y 54 tensores DSpark, ademas de los 3.072 expertos (24 capas x 128 expertos).

El proceso de construccion parte del checkpoint oficial fijado en el commit `c9d0283`. Para SQ-10 y SQ-15 se generaron bloques de expertos de bajo bit con el codificador publico S_K de Strata y escalas de suavizado de la proyeccion Down recuperadas de los ficheros de referencia; donde el NVFP4 de origen y el SF4 destino compartian layout se conservaron codigos y escalas originales. SQ-20 utiliza 2.560 expertos SF4 y 512 expertos MX8, preservando layouts nativos de codigo y escala, y el directorio de expertos coincide con los digests SHA-256 oficiales de SQ-20.

La parte de alineacion no se reentreno: el unico ajuste posterior es el pase Heretic ARA (version 2.1.0, rango 16, 32 prompts de calibracion por perfil, 16 de `harmless_alpaca` y 16 de `harmful_behaviors`). ARA modifica la proyeccion de salida de atencion en cada una de las 24 capas fisicas, manteniendo intactos los codecs asignados a los expertos. La calibracion capturo entradas y salidas de modulo a lo largo de los pases recurrentes del modelo.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, por lo que acepta imagen y texto como entrada.
- Procesamiento de imagen: requiere adjuntar el modulo separado `Inkling-2-Mini-Vision-v2.strata`; sin el, el modelo opera solo sobre texto.
- Decodificacion especulativa nativa: cada fichero `.strata` incluye el decodificador DSpark, que acelera la generacion aceptando tokens candidatos de un modelo borrador integrado.
- Razonamiento multi-paso: el bucle recurrente del modelo base esta disenado para reutilizar capas en varios pases; la model card no detalla modos de pensamiento explicitos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no enumera idiomas.
- Modificacion de comportamiento: el pase ARA reduce rechazos en las proyecciones de atencion, lo que cambia la distribucion de respuestas respecto al modelo base.
- No se documentan capacidades de audio ni de vision por video.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el perfil SQ-10 de 10,48 GB cabe en tarjetas de 12-16 GB y permite ejecutar un MoE multimodal sin infraestructura de servidor, usando el runner `strata-inkling` 0.1.71 o la aplicacion DELTA MINI en Windows.
- Prototipado rapido de asistentes multimodales: con el modulo de vision v2 adjunto, el modelo puede responder preguntas sobre capturas, diagramas o documentos escaneados en un entorno de desarrollo sin coste de API.
- Evaluacion de tecnicas de cuantizacion MoE: los tres perfiles permiten medir en la practica el impacto de S2_K frente a S3_K, S4_K, S5_K, SF4 y MX8 sobre la misma arquitectura, util para investigacion en compresion de modelos.
- Investigacion sobre alineacion y rechazos: el pase ARA documentado (rango 16, 32 prompts, ablacion sobre proyecciones de atencion) sirve como caso reproducible para estudiar como se localiza el comportamiento de rechazo en transformers MoE.
- Generacion de codigo y texto tecnico en local: el modelo base es de proposito general; el perfil SQ-20 de 19,35 GB, con expertos SF4 y MX8, es el candidato para tareas que requieren mayor fidelidad numerica, siempre que la VRAM lo permita.
- Servicio interno con requisitos de privacidad: al ejecutarse completamente en local y bajo Apache 2.0, encaja en escenarios donde los datos no pueden salir de la organizacion, como analisis de documentos internos con entrada de imagen.
- Pruebas de inferencia especulativa: la inclusion de DSpark en cada fichero permite medir ganancias de throughput de decodificacion especulativa sobre el mismo checkpoint cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, ni comparaciones numericas entre los tres perfiles SQ.

## Requisitos de hardware

- VRAM estimada: el perfil SQ-10 (10,48 GB) requiere al menos 12 GB de VRAM para pesos mas cache KV; SQ-15 (14,35 GB) apunta a 16-24 GB; SQ-20 (19,35 GB) requiere 24 GB o mas.
- El modulo de vision `Inkling-2-Mini-Vision-v2.strata` es un fichero adicional y consume VRAM extra no cuantificada en la informacion disponible.
- GPU de consumo: SQ-10 es viable en RTX 4070 Ti Super, RTX 4080 y RTX 4090 (16-24 GB); SQ-15 encaja en RTX 4090 y en tarjetas de 24 GB; SQ-20 queda al limite en 24 GB y es mas comodo en 32 GB o mas.
- GPU de datacenter: A100 40/80 GB, H100 y L40S cubren los tres perfiles con margen para contexto largo y vision.
- Opciones de despliegue: runner nativo `strata-inkling` 0.1.71 con Strata v0.2.23; en Windows, la aplicacion DELTA MINI incluye los tres perfiles en su lista de modelos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.strata` es propietario del ecosistema Strata.
- Latencia y throughput: no disponibles. La presencia de DSpark sugiere mejoras en decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini SQ-10 (este) | no disponible (MoE, 24x128 expertos) | no disponible | S2_K, S3_K, SF4 | Apache 2.0 | `.strata` |
| Inkling-2-Mini SQ-15 (este) | idem | no disponible | S3_K, S4_K, S5_K, SF4 | Apache 2.0 | `.strata` |
| Inkling-2-Mini SQ-20 (este) | idem | no disponible | SF4, MX8 | Apache 2.0 | `.strata` |
| Inkling-2-Mini (base, Thinking Machines) | no disponible | no disponible | NVFP4, MXFP8 | no disponible en la informacion | safetensors |
| Inkling-2-Mini-Strata (referencia) | idem | no disponible | asignacion global_hessian_knapsack_v2 | no disponible en la informacion | `.strata` |

No se dispone de datos de rendimiento que permitan comparar estos perfiles con alternativas de otros autores; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- El pase Heretic ARA suprime rechazos modificando las proyecciones de atencion; esto puede degradar la seguridad del modelo en produccion y aumentar la probabilidad de respuestas a solicitudes que el modelo base rechazaria. No es un modelo recomendado para aplicaciones orientadas al publico sin capas de moderacion externas.
- La calibracion de ARA uso solo 32 prompts (16 benignos y 16 de comportamientos daninos); el efecto de la ablacion puede no generalizar bien fuera de esa distribucion.
- La asignacion de precision se recupero de manifiestos publicos, pero las puntuaciones Hessian subyacentes y el ranking continuo de sensibilidad quedan indeterminados; los perfiles SQ son reconstrucciones, no los artefactos originales de Strata.
- La cuantizacion agresiva en SQ-10 (S2_K en muchos expertos) implica perdida de calidad no cuantificada; no hay benchmarks que permitan saber cuanto se degrada frente a SQ-20.
- El formato `.strata` es propietario: no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el despliegue en infraestructura estandar.
- La vision requiere un fichero adicional; sin el, el modelo no procesa imagenes pese a que el pipeline declarado sea `image-text-to-text`.
- No se documentan idiomas soportados; el rendimiento en castellano es desconocido.
- No hay informacion sobre sesgos, riesgo de alucinacion especifico ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoundRobin237/Inkling-2-Mini-SQ-10-15-20-Heretic-ARA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint base fijado: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Release de referencia Strata: https://huggingface.co/strata-engine/Inkling-2-Mini-Strata
- Commit de referencia Strata: https://huggingface.co/strata-engine/Inkling-2-Mini-Strata/tree/5623ceb47d7a01db827460ce1c23e7818a75661b
- Modulo de vision: https://huggingface.co/strata-engine/Inkling-2-Mini-Strata/blob/5623ceb47d7a01db827460ce1c23e7818a75661b/Inkling-2-Mini-Vision-v2.strata
- Heretic (ARA): https://github.com/p-e-w/heretic
- Runner Strata: https://github.com/Niko1221/Strata
- DELTA MINI (Windows): https://github.com/LEPTONNW/DELTA_mini/releases/latest
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
