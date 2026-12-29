# tysirai/MGP-STR-Base-Union14M-STR

## Resumen

MGP-STR-Base-Union14M-STR es un modelo de reconocimiento de texto en escenas (Scene Text Recognition, STR) publicado por tysirai, orientado a la tarea image-to-text: recibe una imagen con texto y devuelve la transcripcion. El modelo sigue el linaje MGP-STR (Multi-Granularity Prediction for Scene Text Recognition, arXiv:2209.03592) y se ha entrenado con una mezcla de datos sinteticos (MJSynth, SynthText), datos reales y el conjunto Union14M-L.

Con 147.952.305 parametros y un repositorio de 0,6 GB en formato safetensors, es un modelo de tamano medio-alto dentro de la categoria STR, pensado para transcripcion de texto en imagenes de exterior y entornos no controlados. Su relevancia actual radica en que declara resultados muy altos en benchmarks clasicos (IIIT5K, SVT, IC03, IC13) y, a la vez, cobertura de escenarios dificiles de Union14M-L (curvo, multi-orientado, artistico), lo que lo hace util como componente de OCR en pipelines de extraccion de informacion.

La licencia Apache-2.0 facilita su uso comercial e integracion en productos, aunque el autor marca los datos de entrenamiento como "unknown" en los metadatos de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo tipo transformer de la familia MGP-STR, segun el identificador y la referencia arXiv:2209.03592; no se detalla en la informacion proporcionada) |
| Parametros totales | 147.952.305 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los metadatos indican "no disponibles"; los datasets de entrenamiento son de texto latino) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: unknown |
| Formato de pesos | safetensors |
| Tarea | image-to-text / str/recognition |
| Libreria | tysirai |
| Tamano del repositorio | 0,6 GB |
| Descargas / likes | 486 descargas / 0 likes |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de la referencia a MGP-STR (arXiv:2209.03592), que corresponde a un enfoque de prediccion multi-granularidad para reconocimiento de texto en escenas. Tampoco se indica el numero de capas, dimensiones ocultas, mecanismo de atencion ni el esquema de tokenizacion.

En cuanto a los datos, la model card lista MJSynth, SynthText, Real y Union14M-L como datasets de entrenamiento, lo que combina datos sinteticos de texto renderizado con datos reales y con el conjunto Union14M-L, orientado a escenarios dificiles de reconocimiento. No se especifica el numero de tokens, la composicion exacta del dataset, ni si se emplearon etapas de RLHF o DPO (poco habituales en modelos de reconocimiento).

La innovacion tecnica que cabe atribuir al modelo, a partir de su identificador, es la aplicacion del esquema MGP-STR sobre un backbone "Base" a datos de gran escala (Union14M). No se han proporcionado detalles adicionales sobre la decodificacion ni sobre mejoras especificas de inferencia.

## Capacidades

- Reconocimiento de texto en imagenes (image-to-text): transcripcion de palabras y lineas de texto en escenas naturales.
- Cobertura de texto en condiciones dificiles: segun los resultados declarados, maneja texto curvo, multi-orientado y artistico (subconjuntos de Union14M-L).
- Rendimiento declarado alto en benchmarks de texto en escenas: IIIT5K, SVT, IC03, IC13, SVTP, CUTE80.
- Reconocimiento de texto en dominios mas dificiles: IC15, SVHN, COCO-Text-V2 y TextZoom, con metricas reportadas (ver seccion de benchmarks).
- Metricas de evaluacion soportadas en los resultados declarados: word accuracy y 1 - NED (distancia de edicion normalizada).
- No se ha documentado soporte de tool calling, agentes, modo "thinking" ni capacidades de vision generalista (descripcion de imagenes, VQA).

## Casos de uso

- Digitalizacion de documentos y formularios: el modelo se puede usar como etapa OCR sobre recortes de texto en imagenes de documentos; su precision declarada en IC03/IC13 (entorno al 98 % de word accuracy) es adecuada para pipelines de extraccion de campos.
- Lectura automatica de matricula o rotulos y carteles en calles: los benchmarks SVT y SVTP (98,3 % y 95,5 % de word accuracy declarados) lo hacen apto para escenas de exterior con variaciones de perspectiva.
- Procesamiento de imagenes de comercio electronico (precios, etiquetas, embalajes): con 87,18 % de word accuracy declarado en SVHN y 86,9 % en COCO-Text-V2, se puede integrar en extraccion de texto de producto, aunque conviene validar con datos propios.
- Reconocimiento de texto artistico o estilizado (carteles, logotipos, tipografias decorativas): el subconjunto artistico de Union14M-L reporta 87,67 % de word accuracy, util en moderacion de contenido o indexacion de imagenes.
- OCR de texto curvo y multi-orientado en fotografias: los subconjuntos curve (95,3 %) y multi-oriented (92,91 %) lo hacen util para fotografias de libros, etiquetas cilindricas o senales rotadas.
- Indexacion y busqueda de imagenes por texto: se puede ejecutar el modelo sobre corpus de imagenes para extraer texto y construir un indice de busqueda full-text, combinando la salida con un motor de busqueda.
- Componente de preprocesado en pipelines de IA generativa: usar el modelo para extraer texto de imagenes antes de pasarlo a un LLM, por ejemplo en analisis de capturas de pantalla o interfaces.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados). La fuente comun es el dataset tysirai/STR-Leaderboard-results (version 2026.6, run c08322643a56f299).

| Dataset | Split | Word accuracy (%) | 1 - NED (%) |
|---|---|---|---|
| IIIT5K | test | 98,07 | 99,52 |
| SVT | test | 98,30 | 99,62 |
| IC03 | test | 98,11 | 98,85 |
| IC13 | test | 98,26 | 99,21 |
| IC15 | test | 89,99 | 96,25 |
| SVTP | test | 95,50 | 98,56 |
| CUTE80 | test | 97,92 | 99,00 |
| SVHN | test | 87,18 | 87,62 |
| COCO-Text-V2 | valid | 86,90 | 93,39 |
| TextZoom | test | 95,15 | 97,32 |
| Union14M-L curve | benchmark_curve | 95,30 | 98,65 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 92,91 | 97,14 |
| Union14M-L artistic | benchmark_artistic | 87,67 | no disponible en la informacion proporcionada |

No se han proporcionado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se han publicado cifras oficiales. Con 147.952.305 parametros en FP16 (aproximadamente 296 MB de pesos), el modelo ocuparia del orden de 0,3 a 0,5 GB de VRAM en funcion del lote y del tamano de las imagenes de entrada; estas cifras son estimaciones a partir del tamano de parametros, no datos del autor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; tarjetas consumer como RTX 3060, RTX 4060 o RTX 4090 son mas que suficientes para inferencia en lote.
- Cabe en consumer GPU: si, con margen amplio, dado el tamano del modelo (0,6 GB de repositorio).
- Opciones de despliegue: no disponible (no se especifican integraciones con vLLM, llama.cpp, Ollama, TGI ni otros servidores; la libreria indicada es "tysirai", por lo que la integracion dependera de dicha libreria).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos en la informacion proporcionada para comparar este modelo con alternativas concretas de la misma categoria; los benchmarks declarados no incluyen comparativas con otros modelos.

| Modelo | Parametros | Contexto | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MGP-STR-Base-Union14M-STR | 147.952.305 | no disponible | 98,07 % (declarado) | Apache-2.0 | Hugging Face (tysirai) |
| Alternativas de la familia MGP-STR | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas STR de referencia (ICDAR) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados no verificados: todos los benchmarks del model-index figuran con "verified": false y proceden del propio autor, por lo que conviene reproducirlos con datos propios antes de tomar decisiones.
- Sesgos conocidos: no se documentan; sin embargo, el entrenamiento con MJSynth, SynthText y Union14M-L se orienta a texto en alfabeto latino, por lo que el rendimiento fuera de ese conjunto de caracteres no esta garantizado.
- Riesgo de alucinacion: en tareas de reconocimiento de texto, el modelo puede devolver transcripciones plausibles pero incorrectas en imagenes borrosas o con oclusiones; en los conjuntos mas dificiles (SVHN, COCO-Text-V2) la word accuracy declarada baja al entorno del 87 %.
- Limitaciones de contexto o idioma: no se proporciona informacion sobre idiomas soportados ni sobre longitud maxima de texto reconocido.
- Restricciones de licencia: la licencia es Apache-2.0 para codigo y pesos, pero la model card marca la licencia de los datos de entrenamiento como "unknown", lo que puede requerir revision legal si se redistribuye el modelo en entornos comerciales regulados.
- Alucinacion de texto fuera de vocabulario: no se detalla el vocabulario ni el mecanismo de decodificacion, por lo que no se puede predecir el comportamiento con caracteres exoticos o simbolos.
- Dependencia de la libreria "tysirai": no hay documentacion de integracion con frameworks estandar (Transformers, ONNX, TensorRT) en la informacion disponible.
- El repositorio tiene 0,6 GB, lo que sugiere pesos adicionales o ficheros auxiliares; no se detalla su contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MGP-STR-Base-Union14M-STR
- Paper de referencia (MGP-STR): https://arxiv.org/abs/2209.03592
- Resultados de leaderboard (fuente de los benchmarks): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Datasets de evaluacion referenciados: tysirai/IIIT5K-STR, tysirai/SVT-STR, tysirai/IC03-STR, tysirai/IC13-STR, tysirai/IC15-STR, tysirai/SVTP-STR, tysirai/CUTE80-STR, tysirai/SVHN-STR, tysirai/COCO-Text-V2-STR, tysirai/TextZoom-STR, tysirai/Union14M-L-STR (todos bajo https://huggingface.co/datasets/tysirai/)
- Datasets de entrenamiento mencionados: MJSynth, SynthText, Real, Union14M-L (sin URL proporcionada)
