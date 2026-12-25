# shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF

## Resumen

SpectraMind Q - Muse Glimmer 1.5 30B es un ajuste fino (finetune) de tipo LoRA sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B` de Meta AI, publicado por el autor `shafire` (Shafaet Brady Hussain, TalkToAI Research) y distribuido en formato GGUF para su uso con llama.cpp. El modelo tiene 30 000 millones de parámetros y está orientado a inferencia local y offline, con especial enfasis en GPUs de consumo: el autor demuestra que las tres cuantizaciones disponibles (Q3_K_M, Q4_K_M y Q5_K_M) pueden ejecutarse en una RTX 3050 de 8 GB repartiendo capas entre CPU y GPU con 32 GB de RAM de sistema.

La publicación se acompaña de un estudio empírico con 64 preguntas comparando el modelo con SpectraMind Q sobre Qwen4. Segun los datos del autor, la cuantizacion Q4_K_M acerto 35 de 64 respuestas exactas, frente a 32 de la variante sobre Qwen4 y 31 de Q5_K_M sobre el mismo Muse Glimmer. El paquete incluye tambien una linea de evaluacion de rechazos (refusal) orientada a investigacion sin censura, aunque no se publican resultados numericos de esa prueba.

El modelo es relevante ahora porque combina una arquitectura de 30B con cuantizaciones de 15 a 21 GB y una licencia Apache 2.0 permisiva, lo que lo convierte en una opcion practica para investigadores que quieren ejecutar modelos grandes en hardware modesto sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse-Glimmer 1.5 30B de Meta AI; arquitectura interna no especificada) |
| Parametros totales | 30 000 millones (segun nombre y model card; recuento no verificado por el autor) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q3_K_M (15,15 GB), Q4_K_M (18,16 GB), Q5_K_M (20,77 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Relacion con el modelo base | Finetune mediante LoRA |
| Tamano total del repositorio | 54,1 GB |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B`: la model card no detalla si se trata de un transformer denso o MoE, ni su numero de capas, dimensiones o mecanismo de atencion. El modelo se presenta como un finetune mediante LoRA del base, del que se conserva el tokenizador y la plantilla de chat. Las actualizaciones de atencion entrenadas se incluyen dentro de cada archivo GGUF.

No se documenta el volumen de datos de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. Tampoco se especifica la precision de entrenamiento ni si se aplicaron tecnicas de decodificacion especulativa; de hecho, el autor indica explicitamente que estos builds omiten el proyector de vision y el modelo borrador especulativo del base, por lo que son modelos solo de texto. La innovacion tecnica destacada es la distribucion en cuantizaciones k-quant con inclusion de actualizaciones LoRA, torrents con feeds verificados y sumas SHA-256 para reproducibilidad.

## Capacidades

- Generacion de texto y razonamiento en ingles, con una linea de ajuste orientada a matematicas y computacion cuantica (segun los tags `mathematics` y `quantum-computing` del autor).
- Evaluacion de rechazos (refusal evaluation) e investigacion sin censura, promocionada por el autor como "uncensored research".
- Asistente de investigacion y comparacion de modelos (tag `qwen4-comparison`).
- Inferencia local y offline mediante llama.cpp, con soporte de Vulkan.
- Integracion con TalkToAi Code mediante configuracion en un clic.
- Modelo solo de texto: no incluye vision ni proyector multimodal.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido (thinking).

## Casos de uso

- Evaluacion de rechazos y estudio de comportamiento: el modelo se publica expresamente para analizar patrones de rechazo y sesgos de seguridad en modelos de 30B, gracias a su licencia Apache 2.0 y a los artefactos de reproduccion incluidos.
- Experimentacion local en hardware de consumo: investigadores con una GPU de 8 GB y 32 GB de RAM pueden ejecutar un modelo de 30B con Q4_K_M (18,16 GB) repartiendo 16 capas en GPU, a una velocidad medida de 2,89 tokens por segundo.
- Comparativa de modelos y reproducibilidad: el paquete incluye el estudio sobre 64 preguntas, el codigo de comparacion y archivos torrent con feeds verificados, lo que permite repetir la comparacion frente a SpectraMind Q sobre Qwen4.
- Asistente de investigacion offline: para entornos sin conectividad (entornos industriales, aeronauticos o academicos), el modelo se puede cargar directamente en llama.cpp sin enviar datos a la nube.
- Discusion de matematicas y computacion cuantica: los tags del autor incluyen estas areas, por lo que el modelo puede usarse como asistente conversacional en esas tematicas, aunque no hay benchmarks publicados que cuantifiquen su rendimiento.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial, lo que facilita integrar el modelo en prototipos y productos sin restricciones de licencia adicionales.
- Integracion en flujos TalkToAi Code: el autor proporciona una configuracion de un clic para utilizarlo como modelo de codigo y chat dentro de esa herramienta.

## Benchmarks y rendimiento

El autor compara SpectraMind Q sobre Muse Glimmer 1.5 30B frente a SpectraMind Q sobre Qwen4 en un conjunto de 64 preguntas de respuesta corta, ejecutado localmente en un Intel Core i5-6400 con Windows 11, 32 GB de RAM y una RTX 3050 de 8 GB. La metrica es el numero de respuestas exactas coincidentes.

| Modelo y cuantizacion | Respuestas exactas (sobre 64) |
|---|---|
| SpectraMind Q - Muse Glimmer 1.5 30B Q4_K_M | 35 |
| SpectraMind Q - Qwen4 | 32 |
| SpectraMind Q - Muse Glimmer 1.5 30B Q5_K_M | 31 |
| SpectraMind Q - Muse Glimmer 1.5 30B Q3_K_M | 29 |

Rendimiento medido localmente (tokens generados dividido por tiempo de generacion, mediana de tiempo de pared por llamada):

| Cuantizacion | Tamano | Capas en GPU | Tokens/s | Mediana |
|---|---:|---:|---:|---:|
| Q3_K_M | 15,15 GB | 19 | 3,27 | 5,3 s |
| Q4_K_M | 18,16 GB | 16 | 2,89 | 6,1 s |
| Q5_K_M | 20,77 GB | 14 | 2,07 | 8,0 s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: los tres archivos exceden los 8 GB de VRAM disponibles en la RTX 3050 del autor; Q4_K_M (18,16 GB), Q5_K_M (20,77 GB) y Q3_K_M (15,15 GB) requieren repartir capas entre CPU y GPU.
- Configuracion de referencia del autor: Intel Core i5-6400, 32 GB de RAM y RTX 3050 de 8 GB, con 14 a 19 capas en GPU segun la cuantizacion.
- GPU recomendadas: el autor demuestra compatibilidad con RTX 3050 de 8 GB (alojando una fraccion de las capas); no se publican mediciones en A100, H100 ni RTX 4090.
- Capacidad en GPU de consumo: cabe completo en GPUs con 24 GB o mas de VRAM solo en Q3_K_M (15,15 GB) y Q4_K_M (18,16 GB); Q5_K_M (20,77 GB) se acerca al limite de 24 GB y requeriria contabilizar el contexto y los buffers. No hay datos publicados para estas configuraciones.
- Despliegue: llama.cpp (soporte de carga directa de un unico archivo GGUF), backend Vulkan, torrents con semillas de Academic Torrents, OpenTrackr, Demonii y Hugging Face, y la integracion TalkToAi Code.
- Latencia y throughput: 2,07 a 3,27 tokens por segundo y medianas de 5,3 a 8,0 segundos por completado en la configuracion citada. Los prefijos de prompt repetidos pueden cachearse; respuestas mas largas y otras maquinas daran tiempos distintos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectraMind Q - Muse Glimmer 1.5 30B Q4_K_M | 30B | No disponible | 35/64 exactas (test del autor) | Apache 2.0 | GGUF en Hugging Face y torrents |
| SpectraMind Q sobre Qwen4 | No disponible | No disponible | 32/64 exactas (mismo test) | No disponible | Segun model card del autor |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | No disponible | No disponible | `meta-models/Muse-Glimmer-1.5-30B` |

No hay datos publicados sobre MMLU, HumanEval ni otros benchmarks estandar que permitan comparar con alternativas como Llama, Mistral o Qwen en igualdad de condiciones.

## Limitaciones y advertencias

- Solo ingles: la model card declara `language: en`, sin datos sobre rendimiento en castellano u otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar tareas de contexto largo con garantias.
- Ausencia de benchmarks estandar: el unico resultado publicado es un test propio de 64 preguntas de respuesta corta, no comparable con MMLU, HumanEval o GSM8K.
- Recuento de parametros no verificado por el autor, segun la propia plataforma.
- Modelo solo de texto: no incluye proyector de vision ni modelo borrador especulativo, lo que descarta tareas multimodales y decodificacion especulativa.
- Etiquetado como "uncensored": el ajuste puede reducir los filtros de seguridad del modelo base; debe revisarse el comportamiento antes de cualquier uso en produccion.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de veracidad.
- Los tiempos de inferencia publicados corresponden a un unico equipo y a respuestas cortas; el rendimiento real variara con la longitud de la respuesta y el hardware.
- Aunque la licencia Apache 2.0 es permisiva, el modelo base `meta-models/Muse-Glimmer-1.5-30B` no tiene licencia documentada en la informacion proporcionada, por lo que conviene verificar sus terminos antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Articulo de investigacion (PDF): https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF/resolve/main/SpectraMind-Q-Glimmer-1.5-study.pdf?download=true
- Paquete de reproduccion offline y codigo: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF/resolve/main/muse-q-reproduction-1.0.zip?download=true
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25402902
- Repositorio de reproduccion en GitHub: https://github.com/ResearchForumOnline/research/tree/main/artifacts/muse-q-glimmer-qwen4-1.0
- Version en Academia.edu: https://www.academia.edu/184338316/Muse_Q_vs_SpectraMind_Q_on_Qwen4_Muse_Glimmer_1_5_30B_Q4_and_Q5_GGUF_versus_Qwen4_35B_A3B
- TalkToAI Research: https://talktoai.org/research/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
- Sumas SHA-256: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF/blob/main/SHA256SUMS
- Academic Torrents Q4: https://academictorrents.com/details/9df048ee9cf4ba701da5f82449830547247fc9bf
- Academic Torrents Q5: https://academictorrents.com/details/3cb61ab732b0798b42a115ccbbc8b3d8d2b63d28
- Academic Torrents Q3: https://academictorrents.com/details/f12c4091cc1e58c9e7d9ae5fc2bd55ddd0a6b6f5
