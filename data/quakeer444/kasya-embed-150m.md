# Quakeer444/Kasya-embed-150M

## Resumen

Kasya-embed-150M es un modelo de embeddings de texto orientado al idioma ruso, desarrollado por el usuario Quakeer444, con 150 millones de parametros y vectores de 768 dimensiones. Se construye sobre `deepvk/RuModernBERT-base` mediante destilacion desde `ai-sage/Giga-Embeddings-instruct-10B-A1.8B-0826` y un posterior ajuste fino contrastivo. Su proposito es ofrecer recuperacion de informacion y similitud semantica de alta calidad en ruso con un coste computacional bajo, algo relevante porque la mayoria de los modelos de embeddings competitivos en ruso superan los 800 millones de parametros.

El modelo es de tipo instruction-based: las consultas y las tareas simetricas se codifican con una instruccion en formato `Instruct: {instruction}\nQuery: {text}`, mientras que los documentos de recuperacion se codifican sin prompt. Segun la model card, encabeza la clasificacion de ruMTEB entre modelos de menos de 1000 millones de parametros con 73,37 puntos en `MTEB(rus, v1.1)` sobre 23 tareas, y obtiene 77,44 en las tres tareas de retrieval.

Su interes practico reside en la combinacion de tamano reducido, contexto de 2048 tokens y latencias de 13 a 24 ms por consulta en CPU, lo que lo hace apto para busqueda semantica en produccion sin GPU dedicada. La licencia Apache-2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base `deepvk/RuModernBERT-base` |
| Parametros totales | 149.014.272 (150M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens de entrada maxima |
| Tipos de cuantizacion | fp32, fp16, bf16, ONNX fp32, ONNX fp16, ONNX int8 (pesos) |
| Idiomas soportados | Ruso (principal); ingles y codigo como secundarios |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32 y fp16), ONNX |
| Dimension del embedding | 768 |
| Pooling | mean, salida normalizada L2 |
| Instrucciones | requeridas en consultas; ninguna en documentos |
| Tamano del repo | 2,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde `deepvk/RuModernBERT-base`. El pipeline de entrenamiento consta de dos fases: primero una destilacion desde el modelo mucho mayor `ai-sage/Giga-Embeddings-instruct-10B-A1.8B-0826` (arquitectura MoE de 10B parametros totales y 1,8B activos), y despues un ajuste fino contrastivo sobre el encoder resultante. El pooling es la media de las representaciones de tokens, con normalizacion L2 de la salida, y los vectores resultantes tienen 768 dimensiones.

Los datos de entrenamiento combinan corpus generales y especializados en ruso e ingles: `epfml/FineWeb2-HQ`, `deepvk/cultura_ru_edu`, `wikimedia/wikipedia`, `HuggingFaceFW/fineweb-edu`, `codefuse-ai/F2LLM-v2`, `hotchpotch/wikipedia-multilingual-synthetic-ir-query`, `miracl/miracl`, `castorini/mr-tydi`, `deepvk/ru-WANLI`, `d0rj/geo-reviews-dataset-2023`, `zloelias/lenta-ru`, `mlsa-iai-msu-lab/ru_sci_bench`, `NiGuLa/Russian_Inappropriate_Messages`, `its5Q/yandex-q`, `blinoff/kinopoisk` y `merionum/ru_paraphraser`, ademas de los conjuntos de evaluacion de ai-forever y mteb empleados para seleccion. Segun el autor, 8 de las 23 tareas de ruMTEB son zero-shot: ninguna particion de sus datasets se uso en entrenamiento ni en seleccion del modelo.

La innovacion principal es la incorporacion de instrucciones por tarea almacenadas en la configuracion del modelo: cada una de las 23 tareas de ruMTEB tiene su propio prompt (por ejemplo `RuBQRetrieval-query` o `KinopoiskClassification`), de modo que la libreria `mteb` los aplica automaticamente. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo de embeddings.

## Capacidades

- Generacion de embeddings de texto para similitud semantica, parafrasis y deduplicacion.
- Recuperacion de informacion (retrieval) consulta-documento con instrucciones especificas para consultas.
- Clasificacion de texto y clasificacion multietiqueta usando los embeddings como caracteristicas.
- Agrupamiento (clustering) de pasajes y deteccion de categorias.
- Reranking de pares de textos.
- Soporte de instrucciones personalizadas en una frase para tareas propias.
- Capacidades multilingues limitadas: ruso como idioma principal, ingles y codigo como secundarios.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades de vision o audio.

## Casos de uso

- Busqueda semantica en ruso: se codifican las consultas con `prompt_name="query"` y los documentos sin prompt, con lo que se obtiene un indice vectorial de 768 dimensiones apto para recuperacion sobre corpus de hasta 2048 tokens por pasaje.
- Deduplicacion de contenidos: usando el prompt `STS` en ambos lados se detectan parafrasis y textos casi identicos en bases de noticias o foros en ruso, como los derivados de `zloelias/lenta-ru`.
- Clasificacion de resenas y opiniones: los embeddings sirven como caracteristicas para clasificadores de sentimiento o tematica, con prompts `Classification` y `MultilabelClassification`, aplicable a resenas de Kinopoisk o geolocalizaciones.
- Agrupamiento de tickets de soporte: con el prompt `Clustering` se agrupan incidencias por tematica y se enrutan automaticamente a los equipos correspondientes.
- Moderacion de contenido: el modelo se entreno con `NiGuLa/Russian_Inappropriate_Messages` y conjuntos de clasificacion de temas sensibles, por lo que puede alimentar filtros de mensajes inapropiados en comunidades rusoparlantes.
- Busqueda en documentacion tecnica y codigo: al tratar el codigo como idioma secundario, permite recuperar fragmentos de codigo o documentacion a partir de consultas en lenguaje natural.
- Reranking en pipelines de RAG: dado su bajo coste, se puede usar como segunda etapa de reordenacion de candidatos recuperados por un modelo mayor, o como encoder principal en despliegues sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `MTEB(rus, v1.1)`, 23 tareas, noviembre de 2026:

| Metrica | Kasya-embed-150M | FRIDA (823M) |
|---|---:|---:|
| MTEB(rus, v1.1), 23 tareas | 73,37 | 71,03 (siguiente mejor) |
| Retrieval (3 tareas) | 77,44 | 77,12 |

| Formato | Tamano | ruMTEB, 23 tareas |
|---|---:|---:|
| fp32 (`model.safetensors`) | 596 MB | 73,37 |
| fp16 (`model.fp16.safetensors`) | 298 MB | 73,38 |
| bf16 | no disponible | 73,37 |
| ONNX fp32 | 597 MB | 73,37 |
| ONNX fp16 | 299 MB | 73,38 |
| ONNX int8 (pesos) | 279 MB | 73,37 |

El autor indica que el modelo queda primero en cinco de los siete tipos de tarea entre los modelos comparados: clasificacion, clustering, clasificacion multietiqueta, reranking y retrieval. No se detallan los resultados por tarea individual en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32, 0,3 GB en fp16 o bf16 y 0,28 GB en ONNX int8, sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; en fp16 el modelo es aproximadamente el doble de rapido que en fp32 y ocupa la mitad de memoria. En CPU con AMX (Intel), bf16 es 3,5 veces mas rapido que fp32.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU y CPU.
- Opciones de despliegue: `sentence-transformers`, `mteb`, ONNX Runtime (sin PyTorch), Text Embeddings Inference (etiqueta `text-embeddings-inference` en el repo) y endpoints compatibles.
- Latencia: 13 a 24 ms por consulta en CPU, segun la model card. El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ruMTEB v1.1 (23 tareas) | Retrieval | Licencia |
|---|---:|---:|---:|---:|---|
| Kasya-embed-150M | 150M | 2048 | 73,37 | 77,44 | Apache-2.0 |
| FRIDA | 823M | no disponible | 71,03 | 77,12 | no disponible |
| Giga-Embeddings-instruct-10B-A1.8B | 10B totales / 1,8B activos | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los datos publicados en la model card; no se dispone de resultados de otros modelos rusos de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en ruso: el rendimiento en castellano, ingles avanzado u otros idiomas no esta documentado y probablemente sea inferior.
- Requiere instrucciones en las consultas: usarlo sin el prompt adecuado puede degradar la calidad de recuperacion.
- Ventana de contexto de 2048 tokens: los documentos mas largos deben truncarse o dividirse en pasajes.
- Riesgo de sesgos derivados de los corpus de entrenamiento (FineWeb2-HQ, Wikipedia, resenas de Kinopoisk y geolocalizaciones), no evaluado en la model card.
- No es un modelo generativo: no puede alucinar texto, pero si producir similitudes erroneas en dominios alejados de los datos de entrenamiento.
- El autor no documenta evaluaciones de robustez ante texto adversarial, jerga o dominios muy especializados.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las licencias de los datasets de entrenamiento si se redistribuye el modelo.
- El modelo es reciente (creado en noviembre de 2026) y con muy pocas descargas (73) y likes (0), por lo que la validacion externa es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quakeer444/Kasya-embed-150M
- Modelo base: https://huggingface.co/deepvk/RuModernBERT-base
- Modelo profesor (destilacion): https://huggingface.co/ai-sage/Giga-Embeddings-instruct-10B-A1.8B-0826
- MTEB: no disponible
- Paper: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
