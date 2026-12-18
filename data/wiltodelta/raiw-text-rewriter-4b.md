# wiltodelta/raiw-text-rewriter-4b

## Resumen

RAIW Factual AI Text Humanizer E4B (identificador interno `gemma4-e4b-v11-2-dpo`) es un modelo de reescritura de prosa factual en nueve idiomas, desarrollado por wiltodelta y publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como un "humanizador" de texto generado por IA: reescribe pasajes manteniendo los hechos y las cifras, pero alterando el estilo para eliminar marcas estilisticas reconocibles de texto sintetico. El modelo se construye sobre `google/gemma-4-E4B-it` mediante un pipeline de SFT seguido de DPO estructural, con filtrado de hechos y de Markdown.

La ficha del modelo indica que esta orientado a Macs Apple Silicon de 8 a 16 GB de RAM y a inferencia local de bajo coste. Los metadatos del Hub registran 7.941.100.874 parametros de pesos completos y un tamano de repositorio de 24,3 GB, lo que corresponde a pesos en `bf16`; el autor describe el modelo como "compacto" y lo acompania de builds cuantizados en MLX 4-bit (3,94 GiB) y GGUF (`Q4_K_M` 4,94 GiB, `Q8_0` 7,43 GiB).

Su relevancia actual reside en la combinacion de una tarea muy especifica (transferencia de estilo factual, con enfasis en preservacion de numeros y listas), soporte multilingue amplio (nueve idiomas) y una licencia permisiva que permite uso comercial sin restricciones adicionales, algo poco habitual en modelos derivados de familias con licencias comunitarias mas restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-E4B-it` (no se detalla la configuracion interna en la informacion disponible) |
| Parametros totales | 7.941.100.874 (metadatos del Hub); el autor denomina al modelo "E4B" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bf16` (pesos originales), MLX 4-bit, GGUF `Q4_K_M` y `Q8_0` |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers), MLX, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se afina con un pipeline de SFT con perdida solo sobre la completacion ("completion-only") en nueve idiomas, seguido de una fase de DPO estructural con filtrado de hechos y de Markdown. El autor indica que se empleo exactamente el mismo pipeline que en su modelo hermano de 12B (`wiltodelta/raiw-text-rewriter-12b`), lo que sugiere una receta comun escalada a dos tamanos. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros de las fases de SFT y DPO.

La innovacion tecnica declarada es el caracter "factual" de la reescritura: el objetivo no es solo cambiar el estilo, sino preservar cifras, hechos y listas durante la transformacion. El modelo se evalua con guardas del propio pipeline (denominadas "RAIW guards") y con un dataset propio, `wiltodelta/ai-text-humanizer-bench`. La model card menciona tambien un modo "fact-masked API" para evaluacion con enmascarado de hechos. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Reescritura de texto generado por IA con transferencia de estilo factual: cambia la forma manteniendo hechos y cifras.
- Preservacion de numeros exactos, listas y estructura de documentos en las evaluaciones publicadas por el autor.
- Soporte multilingue en nueve idiomas: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Orientado a la eliminacion de "marcas de agua" estilisticas de texto IA (el autor lo etiqueta como `ai-watermark-removal`).
- Integracion con la herramienta `remove-ai-watermarks` mediante subcomandos para texto y backends MLX o Transformers.
- Inferencia conversacional y de generacion de texto (`pipeline_tag: text-generation`).
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento extendido, pese a que la etiqueta del Hub incluye `image-text-to-text`.

## Casos de uso

- Normalizacion de borradores editoriales: el modelo reescribe textos generados con asistentes de IA para que suenen mas naturales antes de publicarlos, manteniendo cifras y nombres propios segun las metricas de preservacion reportadas (`num_exact` 18/18 en la evaluacion del autor).
- Limpieza de documentacion tecnica multilingue: al cubrir nueve idiomas, puede aplicarse a guias y manuales traducidos o redactados con IA sin rehacer manualmente cada version.
- Preprocesado en pipelines de contenido: integrado via `remove-ai-watermarks text invisible`, permite procesar lotes de ficheros Markdown en local antes de subirlos a un CMS.
- Ejecucion local en portatiles Apple Silicon: los builds MLX 4-bit (3,94 GiB) y GGUF `Q4_K_M` (4,94 GiB) permiten reescribir documentos en equipos de 8 a 16 GB de RAM sin depender de la nube.
- Servicio de bajo coste en produccion: el modelo en `bf16` ocupa alrededor de 16 GB de pesos, por lo que puede servirse en una unica GPU consumer de gama alta o en una GPU de centro de datos pequena con throughput razonable para tareas de reescritura por lotes.
- Evaluacion de sistemas de deteccion de texto IA: el modelo y su leaderboard asociado (`wiltodelta/ai-text-humanizer-leaderboard`) sirven para probar la robustez de clasificadores tipo Desklib frente a reescrituras controladas.
- Adaptacion de textos academicos o periodisticos: la preservacion de listas y cifras lo hace apto para reescribir resumenes o notas de prensa donde no se pueden alterar datos.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes (evaluacion 1-shot en nueve idiomas):

| Metrica | Resultado |
|---|---|
| H2H multilingue (28 textos, NLI bidireccional con mDeBERTa-v3) | 0,910 |
| NLI en idiomas distintos del ingles | 0,998 |
| Numeros exactos en posts y blogs largos en ingles | 9/12 (75%) |
| Probabilidad media de IA segun Desklib | 0,077 |
| `doc_fact_ok` en modo API con hechos enmascarados (18 documentos) | 18/18 (100%) |
| `num_exact` en el mismo modo | 18/18 (100%) |
| `list_preserved` en el mismo modo | 18/18 (100%) |
| Rechazos completos | 0 |
| Fallos de hechos por candidato | 7 (frente a 21 en la version v7) |
| Tramos sin reescribir | 25,0% |
| NLI en modo API | 0,969 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Pesos `bf16`: 7.941.100.874 parametros, aproximadamente 15,9 GB solo de pesos; con cache KV y overhead de ejecucion se recomienda una GPU con 20-24 GB de VRAM o mas.
- MLX 4-bit en Apple Silicon: 3,94 GiB, ejecutable en Macs de 8 GB de RAM unificada en adelante, segun el autor.
- GGUF `Q4_K_M`: 4,94 GiB; `Q8_0`: 7,43 GiB. Ambos caben en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) con margen para contexto.
- GPU recomendadas para el modelo sin cuantizar: A100 40 GB, H100 o RTX 4090 24 GB; en consumer, RTX 3090/4090 24 GB para `bf16`.
- Opciones de despliegue: Transformers, MLX (Apple Silicon), llama.cpp/GGUF, Ollama (`ollama run wiltodelta/ai-text-humanizer:4b`) y la CLI `remove-ai-watermarks`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-4b | 7,94B (pesos `bf16`) | no disponible | Reescritura factual multilingue (9 idiomas), SFT + DPO | Apache 2.0 | Hugging Face, MLX, GGUF, Ollama |
| wiltodelta/raiw-text-rewriter-12b | no disponible | no disponible | Misma pipeline, version "flagship" de 12B | no disponible | Hugging Face, Ollama |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base instructivo generalista | no disponible | Hugging Face |

La comparativa con otros humanizadores de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La tarea de "eliminar marcas de agua de IA" puede entrar en conflicto con politicas de plataformas, editoriales o instituciones academicas; el usuario debe verificar la normativa aplicable antes de usar el modelo en esos contextos.
- El modelo reescribe texto y puede introducir cambios de matiz o de hecho no detectados por las guardas; las metricas del autor muestran un 25% de tramos sin reescribir y 7 fallos de hechos por candidato en el modo API, lo que indica que la preservacion no es perfecta.
- Riesgo de alucinacion en cifras, nombres propios y referencias, especialmente en textos largos; se recomienda revision humana en contenidos sensibles.
- La longitud de contexto no esta documentada, por lo que no se puede garantizar el comportamiento en documentos muy largos.
- El soporte de nueve idiomas esta declarado, pero las evaluaciones publicadas se centran en ingles y en un conjunto multilingue de 28 textos; el rendimiento en espanol o coreano no se detalla por idioma.
- La licencia Apache 2.0 es permisiva, pero el modelo deriva de `google/gemma-4-E4B-it`; conviene revisar los terminos del modelo base por si imponen condiciones adicionales.
- No se documentan capacidades de tool calling, agentes ni vision, pese a la etiqueta `image-text-to-text` del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Build MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Build GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Modelo hermano de 12B: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Ollama: https://ollama.com/wiltodelta/ai-text-humanizer
- Leaderboard: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Demo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Dataset de evaluacion: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
