# smkrv/letopis-discourse-mmbert-small-int8-coreml

## Resumen

`letopis-discourse-mmbert-small-int8-coreml` es un encoder conversacional multitarea compilado en Core ML y cuantizado a 8 bits, derivado de `jhu-clsp/mmBERT-small`. Lo desarrolla Sergey Makarov (smkrv) como componente opcional on-device de la aplicacion Letopis para macOS 14+ e iOS 17+. Resuelve tareas de analisis de discurso sobre transcripciones de reuniones y llamadas: segmentacion en capitulos por tema, deteccion de preguntas sustantivas, enlace pregunta-respuesta con marcas de tiempo y extraccion de compromisos, decisiones y momentos clave.

El modelo no es un generador de texto, sino un encoder de clasificacion y representacion: backbone de 22 capas con `hidden_size = 384` y `vocab_size = 256000`, ventana fija de 1024 tokens y lenguajes de entrada `input_ids` y `attention_mask` en `Int32`. Su relevancia practica esta en la combinacion de 36 idiomas y 5 alfabetos (cirilico, latino, georgiano, armenio y griego), un tamano de paquete de 150,47 MiB y ejecucion en Apple Neural Engine con una latencia p50 de 58,85 ms por ventana de 1024 tokens en Apple M4.

La licencia Apache 2.0 y el uso exclusivo de corpus permisivos (AMI, ytseg-cc-by y dialogos sinteticos) lo hacen desplegable en productos comerciales. El repo ocupa 0,2 GB y acumula 43 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer multitarea sobre `jhu-clsp/mmBERT-small` (22 capas, `hidden_size = 384`), con cabeceras de proyeccion FP16 sin cuantizar |
| Parametros totales | no disponible (backbone de 22 capas y `hidden_size = 384`; tablas LUT8 de 8 bits sobre todas las proyecciones lineales del backbone) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens por ventana (fija); segmentacion global mediante DP con prefix-sum sobre embeddings |
| Tipos de cuantizacion | LUT8 (tablas de busqueda k-means de 8 bits, `constexpr_lut_to_dense`) en las 88 proyecciones lineales del backbone; embeddings de token `[256000, 384]` normalizados por fila y multiplicados por escalas FP16 `[256000, 1]`; cabeceras de salida en FP16 |
| Idiomas soportados | 36 idiomas y multilenguaje: ru, en, uk, be, kk, uz, ky, tg, az, hy, ka, el, de, fr, es, it, pl, ro, nl, pt, cs, sk, sl, hr, bg, hu, sv, da, fi, et, lv, lt, mt, tt, ba, tk |
| Licencia | Apache 2.0 (backbone `mmBERT-small` bajo MIT) |
| Formato de pesos | Core ML (`MMBertDiscourse.mlmodelc`), 137,39 MiB; `tokenizer.json` minificado de 13,08 MiB; tamano total del bundle 150,47 MiB |

Contrato de E/S del modelo: entrada `input_ids` (`Int32 [1, 1024]`) y `attention_mask` (`Int32 [1, 1024]`); salidas en `Float16`: `unit_logits [1, 1024, 7]` (boundary, q_substantive, request, commitment, decision, salience, title_unit), `title_bio_logits [1, 1024, 3]` (O, B-TITLE, I-TITLE), `unit_emb [1, 1024, 128]` (embeddings de tema normalizados L2), `link_q [1, 1024, 64]` y `link_a [1, 1024, 64]` (vectores de puntero para enlazar pregunta con respuesta, con `no_answer_vec` aprendido en `config.json`). Los tokens especiales de unidad, hablante y pausa se asignan programaticamente en los IDs `7..18` (`<unused0..11>`).

## Arquitectura y entrenamiento

El backbone es `mmBERT-small` de Johns Hopkins University CLSP: un encoder transformer de 22 capas con `hidden_size = 384` y un vocabulario de 256000 tokens, adecuado para 36 idiomas y cinco sistemas de escritura. Sobre ese backbone se anaden cinco cabeceras multitarea que comparten representacion: clasificacion por token de siete etiquetas de discurso (`unit_logits`), etiquetado BIO para spans de titulo (`title_bio_logits`), embeddings de topico de 128 dimensiones para segmentacion global mediante programacion dinamica con sumas prefijas, y dos proyecciones (`link_q`, `link_a`) con las que se calcula un producto escalar para apuntar de una pregunta a su respuesta. La ventana es fija de 1024 tokens y los roles de turno, hablante y pausa se inyectan como tokens especiales.

El entrenamiento se realizo exclusivamente con corpus de licencia permisiva: `AMI Meeting Corpus` (University of Edinburgh y AMI Consortium, CC-BY-4.0), `retkowski/ytseg-cc-by` (Fabian Retkowski, CC-BY-4.0) y un corpus conversacional ASR multilingue de 36 idiomas con 1.619 dialogos multitopicos y 42 reuniones AMI traducidas a escrituras poco representadas, con un 30 % de turnos ASR sin puntuacion. Ese corpus sintetico se genero con `Qwen/Qwen3-30B-A3B-Instruct-2507` (Apache-2.0). No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; el ajuste se describe como fine-tuning multilingue multitarea con calibracion de DP y conversion a Core ML LUT8.

La compresion es la innovacion tecnica principal: cuantizacion LUT8 con tablas k-means en las 88 proyecciones lineales del backbone y escalas por fila para el embedding de vocabulario, manteniendo las cabeceras de salida en FP16 para preservar la precision de los logits. En Apple M4 Neural Engine, con `seq_len = 1024` sobre 36 idiomas y el par bilingue ru-en, el autor reporta 0 NaN/Inf, una similitud coseno media de 0,99983 frente a PyTorch FP32 (minimo 0,99941) y un 99,54 % de acuerdo de signo en las decisiones.

## Capacidades

- Segmentacion de texto y de topico por unidad conversacional: logits `boundary` y `title_unit`, mas embeddings de tema para segmentacion global por programacion dinamica.
- Clasificacion de actos de dialogo por token: pregunta sustantiva, peticion, compromiso, decision y saliencia.
- Extraccion de titulos por spans BIO (`O`, `B-TITLE`, `I-TITLE`).
- Enlazado pregunta-respuesta mediante producto escalar entre punteros `link_q` y `link_a`, con vector `no_answer_vec` para descartar preguntas sin respuesta.
- Deteccion de compromisos y decisiones con marca temporal a nivel de unidad.
- Soporte multilingue de 36 idiomas y cinco alfabetos (cirilico, latino, georgiano, armenio, griego), incluido el par bilingue ru-en.
- Entrada tolerante a ASR sin puntuacion (30 % de turnos sin puntuar en el corpus de entrenamiento).
- Encoding contextual apto para tareas posteriores (clasificacion, clustering de topicos) via `unit_emb`.
- Ejecucion en Apple Neural Engine en macOS 14+ e iOS 17+.
- No soporta generacion de texto, tool calling ni function calling, agentes o razonamiento multi-paso: es un encoder de clasificacion y representacion.

## Casos de uso

- Resumen por capitulos de reuniones y llamadas: agrupar unidades conversacionales en capitulos tematicos usando los embeddings `unit_emb` de 128 dimensiones y la segmentacion global por DP, con latencia p50 de 58,85 ms por ventana de 1024 tokens (~1,4 s por una hora de audio), lo que permite procesar una reunion completa en dispositivos Apple sin servidor.
- Enlace de preguntas y respuestas con marca de tiempo: calcular el producto escalar entre `link_q` y `link_a` para asociar cada pregunta sustantiva (`q_substantive`) con la respuesta en la que se resuelve, descartando las que no tienen respuesta gracias a `no_answer_vec`.
- Extraccion automatica de compromisos y decisiones: usar las etiquetas `commitment` y `decision` por unidad para generar listas accionables post-reunion, con la ventaja de que el modelo distingue ambos actos de dialogo en la misma pasada que la segmentacion.
- Deteccion de titulos y puntos clave en transcripciones: aplicar `title_bio_logits` con etiquetado BIO para extraer spans titulares y `salience` para senalar momentos relevantes en llamadas de ventas o soporte.
- Indexacion y busqueda offline de audio de reuniones: encodear localmente las transcripciones en modulos Core ML, manteniendo los datos en el dispositivo; encaja con la propuesta de reuniones offline de Letopis.
- Analisis multiplataforma de transcripciones en 36 idiomas: el modelo cubre ru, uk, kk, uz, ky, tg, az, hy, ka, el, de, fr, es, it y otros, por lo que un unico paquete de 150,47 MiB sirve para equipos y usuarios con distintos idiomas sin modelos por idioma.
- Transformacion de notas de llamada en actas estructuradas: combinar actos de dialogo (`request`, `commitment`, `decision`) con los embeddings de topico para construir un resumen por capitulos y una lista de acciones en una sola inferencia por ventana.
- Clasificacion de turnos de ASR sin puntuacion: el entrenamiento con un 30 % de turnos sin puntuar permite clasificar fronteras y actos en transcripciones automaticas con puntuacion ausente o ruidosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la paridad frente a PyTorch FP32 en Apple M4 Neural Engine con `seq_len = 1024`:

| Metrica | Valor |
|---|---|
| NaN / Inf | 0 |
| Similitud coseno media vs PyTorch FP32 | 0,99983 |
| Similitud coseno minima vs PyTorch FP32 | 0,99941 |
| Acuerdo de signo en decisiones | 99,54 % |
| Latencia p50 por ventana de 1024 tokens | 58,85 ms |
| Latencia estimada por hora de llamada | ~1,4 s |

## Requisitos de hardware

- Inferencia en Apple Neural Engine: macOS 14+ e iOS 17+; el autor valida la paridad con PyTorch FP32 en Apple M4 (58,85 ms p50 por ventana de 1024 tokens).
- Tamano en disco: 137,39 MiB de `MMBertDiscourse.mlmodelc` mas 13,08 MiB de `tokenizer.json`, total 150,47 MiB.
- VRAM y UNA: no disponible; el modelo esta compilado para Core ML y no se publican requisitos de memoria ni de GPU NVIDIA.
- GPUs NVIDIA (A100, H100, RTX 4090): no disponible; no hay pesos en safetensors ni GGUF en el repo.
- Cabe en dispositivos de consumo Apple (iPhone, iPad y Mac con macOS 14+) al ser un modelo Core ML para Neural Engine.
- Opciones de despliegue: Core ML en macOS 14+ e iOS 17+; integracion con Xcode/Core ML y ejecucion en el Neural Engine del Apple silicon. vLLM, llama.cpp, Ollama y TGI no se documentan para este formato.
- Throughput estimado: aproximadamente una ventana de 1024 tokens cada 58,85 ms en Apple M4, lo que equivale a alrededor de 17 ventanas por segundo; no se reportan cifras para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| letopis-discourse-mmbert-small-int8-coreml | no disponible (backbone 22 capas, `hidden_size = 384`) | 1024 tokens por ventana | 0,99983 de similitud coseno vs FP32; 58,85 ms p50 por ventana en M4 NE | Apache 2.0 | Core ML; Hugging Face; Letopis (macOS/iOS) |
| `jhu-clsp/mmBERT-small` (backbone) | no disponible | no disponible | no disponible | MIT | Transformers; Hugging Face |
| `Qwen/Qwen3-30B-A3B-Instruct-2507` (generador usado para datos sinteticos) | 30B totales, ~3B activos (MoE) | no disponible | no disponible | Apache 2.0 | safetensors; Hugging Face |

Las tres entradas no son alternativas equivalentes para la misma tarea: `mmBERT-small` es el encoder base sin las cabeceras de discurso y sin la compilacion para Neural Engine, y `Qwen3-30B-A3B-Instruct-2507` es un generador mucho mayor usado para crear dialogos sinteticos de entrenamiento. No se dispone de resultados de benchmarks publicados para ninguno de los tres en esta ficha.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni function calling y no ejecuta agentes o razonamiento multi-paso.
- La ventana es fija de 1024 tokens; la cobertura de conversaciones largas depende de la segmentacion global por DP y del preprocesado externo con tokens especiales de unidad, hablante y pausa.
- Riesgo de alucinacion estructural: los logits de actos de dialogo y los spans de titulo pueden marcar falsos positivos, por lo que cualquier salida de compromisos o decisiones debe considerarse sugerencia y no dato verificado.
- Riesgo de sesgo por el dataset: el ajuste se apoya en AMI, ytseg-cc-by y dialogos sinteticos generados con Qwen3; dominios como conversaciones informales o jerga tecnica especifica pueden estar subrepresentados.
- Los corpus AMI y ytseg-cc-by son CC-BY-4.0, lo que obliga a mantener la atribucion; el paquete incluye `NOTICE` con las atribuciones.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar los avisos de licencia y de atribucion del backbone MIT y de los corpus CC-BY-4.0.
- Plataforma restringida: la compilacion es Core ML para macOS 14+ e iOS 17+; requiere una ruta de conversion adicional para Linux o GPU no Apple.
- Idiomas poco representados: el entrenamiento incluye 42 reuniones AMI traducidas a escrituras poco representadas; la precision en esos idiomas puede ser menor que en ru o en.
- No se publican numero total de tokens de entrenamiento, composicion detallada del dataset ni evaluaciones por benchmark, lo que limita la comparabilidad con otros encoders de discurso.
- El repo tiene 43 descargas y 0 likes; no hay evidencia de adopcion generalizada ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smkrv/letopis-discourse-mmbert-small-int8-coreml
- Backbone `jhu-clsp/mmBERT-small`: https://huggingface.co/jhu-clsp/mmBERT-small
- Corpus AMI: https://groups.inf.ed.ac.uk/ami/corpus/
- Dataset `retkowski/ytseg-cc-by`: https://huggingface.co/datasets/retkowski/ytseg-cc-by
- Modelo generador de datos sinteticos: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Aplicacion Letopis: https://letopisapp.com/
- Letopis en App Store: https://apps.apple.com/app/id6777051316
- Letopis para iPhone: https://letopisapp.com/iphone/
- Reuniones offline en Letopis: https://letopisapp.com/offline-meetings/
