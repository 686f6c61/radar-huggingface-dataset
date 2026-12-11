# tysirai/Qwen3-VL-32B-FP8-STR

## Resumen

Qwen3-VL-32B-FP8-STR es un modelo de vision-lenguaje (VLM) publicado por el usuario tysirai en Hugging Face, especializado en reconocimiento de texto en escena (STR, *scene text recognition*). Se construye a partir del modelo base Qwen3-VL de 32 000 millones de parametros, cuantizado a FP8 y ajustado especificamente para la tarea de transcribir texto contenido en imagenes a texto plano. El pipeline declarado es `image-to-text` y la libreria asociada es `tysirai`, lo que indica un empaquetado propio del autor.

El modelo resuelve un problema concreto y bien delimitado: la lectura automatica de texto en fotografias de escenas reales (senalizacion, matricula, carteles, documentos fotografiados). Frente a los modelos STR clasicos, que suelen ser CNN+CTC o encoder-decoder ligeros, aqui se aprovecha la capacidad de razonamiento visual de un VLM de 32B, lo que permite abordar condiciones dificiles como orientaciones multiples, curvas, estilos artisticos o texto muy degradado, a costa de un coste computacional mucho mayor.

La relevancia actual del modelo es doble: por un lado demuestra la tendencia de adaptar VLMs grandes a tareas de vision especializadas mediante ajuste fino; por otro, su licencia Apache-2.0 y su empaquetado en FP8 lo hacen atractivo para despliegues en produccion donde el coste por inferencia importa. No obstante, la informacion publica disponible es escasa: no hay model card descriptiva, no se detallan los datos de entrenamiento y el repositorio aparece con un tamano de 0.0 GB, lo que sugiere que los pesos podrian no estar alojados o que el modelo se sirve de forma hosted.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3-VL, transformer multimodal) |
| Parametros totales | 32 000 millones (32B, segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (segun nombre del modelo); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo, pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors (tag del repositorio); no se confirma GGUF |

## Arquitectura y entrenamiento

El modelo se presenta como una adaptacion de Qwen3-VL, un VLM transformer que combina un encoder visual con un decoder de lenguaje. El sufijo "FP8" indica que los pesos se han cuantizado a 8 bits en coma flotante, lo que reduce el uso de memoria y acelera la inferencia en hardware compatible (GPU Hopper y posteriores, o GPUs con soporte de FP8). El sufijo "STR" indica el ajuste fino para *scene text recognition*.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. La model card solo declara la tarea (`str/recognition`), la licencia y los resultados de benchmark, pero no describe el proceso de entrenamiento. El campo `training_data: undisclosed` confirma que el autor no revela los datos usados para el ajuste.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de texto contenido en imagenes a texto plano, tarea principal del modelo.
- Manejo de texto en condiciones dificiles: curvas, orientaciones multiples, estilos artisticos y texto degradado, segun los benchmarks Union14M-L.
- Procesamiento de imagenes de documentos y fotografias: adecuado para digitalizacion de carteles, senalizacion y documentos fotografiados.
- Capacidades heredadas de Qwen3-VL: al derivar de un VLM general, es probable que conserve generacion de texto y comprension visual, aunque no se documenta explicitamente.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Digitalizacion de documentos fotografiados: el modelo transcribe texto de fotografias de documentos, facturas o formularios, aprovechando su entrenamiento especifico en STR para manejar perspectivas y curvaturas.
- Lectura de senalizacion y carteles en imagenes: util para sistemas de navegacion asistida o inventariado urbano, donde el texto aparece en orientaciones y estilos variados.
- Reconocimiento de matriculas y texto en vehiculos: el modelo puede transcribir texto en escenas de trafico, aunque su rendimiento en IC15 (78,48 % de word accuracy) sugiere cautela en entornos muy desordenados.
- Extraccion de texto en imagenes de redes sociales o contenido generado por usuarios: el modelo maneja estilos artisticos (74,56 % en Union14M-L artistic), adecuado para moderacion o indexacion de contenido visual.
- Procesamiento de documentos historicos o degradados: su rendimiento en TextZoom (88,22 %) lo hace util para texto con variaciones de escala y calidad.
- Pipelines de accesibilidad: conversion de texto en imagenes a voz o texto legible para personas con discapacidad visual, integrado en aplicaciones moviles.
- Automatizacion de archivo y catalogacion: transcripcion masiva de imagenes de archivo para generar metadatos buscables.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`). Metrica: word accuracy y 1 - NED (normalized edit distance).

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 96,73 | 99,04 |
| SVT | 89,95 | 94,42 |
| IC03 | 93,96 | 96,46 |
| IC13 | 93,79 | 97,01 |
| IC15 | 78,48 | 88,97 |
| SVTP | 80,93 | 89,05 |
| CUTE80 | 94,44 | 97,19 |
| SVHN | 51,60 | 55,42 |
| COCO-Text-V2 (valid) | 64,80 | 78,05 |
| TextZoom | 88,22 | 91,95 |
| Union14M-L curve | 89,16 | 96,74 |
| Union14M-L multi-oriented | 81,59 | 90,89 |
| Union14M-L artistic | 74,56 | no disponible en el extracto |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Los datos anteriores proceden del board "TysirAI str board 2026.6" (run 9f26cb5b7c114cbf) y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32B parametros en FP8, se requieren aproximadamente 32 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, entre 40 y 48 GB de VRAM para inferencia comoda.
- GPU recomendadas: H100 (80 GB), A100 (80 GB), L40S (48 GB); en GPUs consumer, una RTX 4090 (24 GB) no es suficiente para FP8 de 32B sin offloading o cuantizacion adicional.
- Cabe en consumer GPU: no de forma nativa en FP8; requeriria cuantizacion a 4 bits (GGUF/AWQ) para caber en 24 GB, no confirmada por el autor.
- Opciones de despliegue: vLLM y TGI son las opciones mas plausibles para FP8 en GPUs de datacenter; llama.cpp/Ollama solo si existen pesos GGUF (no confirmados). El tag `hosted` sugiere que el modelo puede servirse a traves de la infraestructura del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. La siguiente tabla compara caracteristicas estructurales con alternativas plausibles de la misma categoria (VLM para STR), marcando como "no disponible" los datos no confirmados.

| Modelo | Parametros | Contexto | STR (IC15 word acc.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-32B-FP8-STR (este) | 32B | no disponible | 78,48 % | Apache-2.0 | Hugging Face (hosted) |
| Qwen3-VL-32B (base) | 32B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Modelos STR clasicos (p. ej. PARSeq, ABINet) | < 100M | no disponible | no disponible en esta ficha | variable | Hugging Face / repos |

No se han publicado comparaciones directas con estos u otros modelos en la informacion disponible.

## Limitaciones y advertencias

- Resultados de benchmark no verificados: todos los valores del model-index tienen `verified: false` y proceden del board del propio autor, por lo que deben tomarse con cautela.
- Rendimiento bajo en SVHN (51,60 % word accuracy): el modelo tiene dificultades con texto numerico en escenas naturales, un caso de uso comun en lectura de matriculas o numeros de casa.
- Rendimiento moderado en IC15 (78,48 %) y COCO-Text-V2 (64,80 %): el texto en escenas desordenadas o de baja calidad sigue siendo un punto debil.
- Datos de entrenamiento no revelados: imposibilita evaluar sesgos, cobertura linguistica o posibles filtraciones de los benchmarks.
- Idiomas no declarados: no se puede garantizar soporte multilingue ni calidad en alfabetos no latinos.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen3-VL conviene verificar la licencia del modelo base y de los pesos originales.
- Repositorio de 0.0 GB: no queda claro si los pesos estan realmente alojados o si el modelo se sirve solo de forma hosted, lo que afecta a la reproducibilidad.
- Riesgo de alucinacion: como VLM generativo, puede producir transcripciones plausibles pero incorrectas en imagenes ambiguas; se recomienda validacion posterior en produccion.
- Sin model card descriptiva: no hay informacion sobre preprocesado, formato de prompt ni limitaciones declaradas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-32B-FP8-STR
- Board de resultados STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia (arxiv:2511.21631): https://arxiv.org/abs/2511.21631
