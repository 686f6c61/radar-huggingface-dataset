# smkrv/letopis-discourse-mmbert-small-int8-coreml

## Resumen

`letopis-discourse-mmbert-small-int8-coreml` es un encoder conversacional multitarea derivado de `jhu-clsp/mmBERT-small` (22 capas, `hidden_size = 384`, vocabulario de 256 000 tokens) y compilado a Core ML en formato `mlmodelc` con cuantización de pesos de 8 bits (LUT8). Lo publica el usuario `smkrv` (Sergey Makarov) y está pensado para ejecutarse en el Apple Neural Engine de macOS 14+ e iOS 17+, es decir, inferencia completamente local en dispositivos Apple.

El modelo resuelve tareas de segmentación discursiva y estructuración de conversaciones: detección de fronteras de capítulo o tema, cohesión temática, extracción de preguntas sustantivas, enlazado pregunta-respuesta, detección de compromisos y decisiones, saliencia de unidades y extracción de títulos. Trabaja sobre ventanas fijas de 1024 tokens con identificadores especiales programáticos para unidad, hablante y pausa (`<unused0..11>`, IDs 7..18), y cubre 36 idiomas y cinco alfabetos (cirílico, latino, georgiano, armenio y griego).

Su relevancia actual radica en que ofrece un pipeline de análisis de reuniones y llamadas con licencia Apache 2.0, entrenado solo con corpus comercialmente permisivos (AMI, ytseg-cc-by y diálogos sintéticos generados con Qwen3-30B-A3B-Instruct-2507), y con un paquete de 150,47 MiB que cabe en un móvil o en un portátil Apple sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone `jhu-clsp/mmBERT-small`, 22 capas, `hidden_size = 384`) con cabezas multitarea y proyecciones FP16 sin cuantizar |
| Parametros totales | no disponible (el backbone mmBERT-small no declara el recuento en la informacion proporcionada; el paquete compilado ocupa 137,39 MiB en LUT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens por ventana (fija, `seq_len = 1024`) |
| Tipos de cuantizacion | LUT8 (tablas de búsqueda k-means de 8 bits, `constexpr_lut_to_dense`) en las 88 proyecciones lineales del backbone; embeddings de tokens `[256000, 384]` normalizados por fila y multiplicados por escalas FP16 `[256000, 1]`; cabezas de salida en FP16 sin cuantizar |
| Idiomas soportados | 36 idiomas: ru, en, uk, be, kk, uz, ky, tg, az, hy, ka, el, de, fr, es, it, pl, ro, nl, pt, cs, sk, sl, hr, bg, hu, sv, da, fi, et, lv, lt, mt, tt, ba, tk; cinco alfabetos (cirílico, latino, georgiano, armenio, griego) |
| Licencia | Apache 2.0 (backbone MIT, corpus CC-BY-4.0 y Apache 2.0) |
| Formato de pesos | Core ML (`MMBertDiscourse.mlmodelc`), mas `tokenizer.json` minimizado |

## Arquitectura y entrenamiento

El backbone es `mmBERT-small` de Johns Hopkins University CLSP: un encoder de 22 capas con dimensión oculta 384 y vocabulario de 256 000 tokens. Sobre él se añaden cabezas multitarea que producen, para cada una de las 1024 posiciones de la ventana: `unit_logits` (`[1, 1024, 7]`) con las etiquetas `boundary`, `q_substantive`, `request`, `commitment`, `decision`, `salience` y `title_unit`; `title_bio_logits` (`[1, 1024, 3]`) para spans extractivos de título en formato BIO (`O`, `B-TITLE`, `I-TITLE`); `unit_emb` (`[1, 1024, 128]`) con embeddings temáticos normalizados en L2 para segmentación global mediante programación dinámica con sumas prefijas; y `link_q` / `link_a` (`[1, 1024, 64]`) como vectores de puntero para enlazar preguntas con respuestas mediante producto escalar, con un `no_answer_vec` aprendido en `config.json`.

La ventana es fija a 1024 tokens y se marcan unidad, hablante y pausa con tokens especiales programáticos (`<unused0..11>`, IDs 7..18). El entrenamiento usa exclusivamente corpus comercialmente permisivos: AMI Meeting Corpus (University of Edinburgh, CC-BY-4.0), `retkowski/ytseg-cc-by` (CC-BY-4.0) y un corpus conversacional ASR multilingüe de 36 idiomas con 1 619 diálogos multitópico y 42 reuniones AMI traducidas, que incluye un 30 % de turnos ASR sin puntuación, generado con `Qwen/Qwen3-30B-A3B-Instruct-2507` (Apache 2.0). No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La innovación técnica principal es el contrato de ejecución sobre Apple Neural Engine: cuantización LUT8 de todas las 88 proyecciones lineales, embeddings normalizados por fila con escalas FP16, y una verificación de paridad frente a PyTorch FP32 con 0 NaN/Inf, similitud coseno media de 0,99983 (mínimo 0,99941) y 99,54 % de acuerdo en el signo de las decisiones. En Apple M4 con `seq_len = 1024` y 36 idiomas más el par bilingüe ru-en, la latencia es de 58,85 ms de mediana por ventana de 1024 tokens, aproximadamente 1,4 s por una llamada de una hora.

## Capacidades

- Segmentación de texto y de temas: detección de fronteras de capítulo o tópico por unidad discursiva, con segmentación global calibrada por programación dinámica sobre embeddings temáticos.
- Detección de actos de diálogo: clasificación de peticiones (`request`), compromisos (`commitment`) y decisiones (`decision`) a nivel de unidad.
- Detección de preguntas sustantivas (`q_substantive`) y enlazado pregunta-respuesta mediante punteros `link_q` / `link_a` con opción explícita de "sin respuesta".
- Extracción de títulos extractivos por spans BIO y puntuación de saliencia de unidades para identificar momentos clave.
- Cohesión temática: embeddings de 128 dimensiones normalizados en L2 reutilizables para agrupación y recuperación.
- Capacidad multilingüe en 36 idiomas y cinco alfabetos, con robustez ante transcripciones ASR sin puntuación (30 % del corpus de entrenamiento).
- Ejecución en dispositivo con Core ML y Apple Neural Engine en macOS 14+ e iOS 17+.
- No dispone de generación de texto libre, tool calling, modo de razonamiento extendido, visión ni audio: es un encoder discriminativo, no un modelo generativo.

## Casos de uso

- Actas automáticas de reuniones en local: el modelo marca fronteras de tema y unidades de saliencia sobre ventanas de 1024 tokens, lo que permite construir capítulos y resúmenes extractivos sin enviar audio ni transcripciones a la nube, algo crítico en entornos corporativos con datos confidenciales.
- Extracción de acuerdos y compromisos: las cabezas `commitment` y `decision` identifican frases donde se cierran tareas o se toman decisiones, lo que sirve para generar listas de acciones en herramientas de gestión de proyectos.
- Enlazado de preguntas y respuestas en soporte técnico: los punteros `link_q` / `link_a` asocian cada pregunta sustantiva con la respuesta correspondiente en la misma llamada o hilo, con un vector `no_answer_vec` para descartar preguntas sin contestar.
- Análisis de llamadas de atención al cliente en iOS: al caber en 150,47 MiB y ejecutarse en el Neural Engine, se puede integrar en una app que procese grabaciones en el propio dispositivo, cumpliendo requisitos de privacidad y residencia de datos.
- Segmentación de pódcast y vídeo multilingüe: combinado con `ytseg-cc-by` como dominio de entrenamiento, permite dividir transcripciones largas en capítulos temáticos coherentes y extraer títulos BIO para interfaces de navegación.
- Procesamiento de transcripciones ASR sin puntuar: el entrenamiento con un 30 % de turnos sin puntuación lo hace adecuado para pipelines que reciben salida cruda de reconocimiento de voz en 36 idiomas antes de aplicar corrección o formateo.
- Indexación y búsqueda semántica de conversaciones: los embeddings `unit_emb` de 128 dimensiones normalizados permiten construir un índice vectorial local para recuperar fragmentos de reuniones por tema sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos proporcionados son de paridad y latencia en Apple M4 Neural Engine (`seq_len = 1024`, 36 idiomas más ru-en):

| Metrica | Valor |
|---|---|
| NaN/Inf en salida | 0 |
| Similitud coseno media vs PyTorch FP32 | 0,99983 |
| Similitud coseno minima vs PyTorch FP32 | 0,99941 |
| Acuerdo en el signo de decisiones | 99,54 % |
| Latencia mediana por ventana de 1024 tokens | 58,85 ms |
| Tiempo estimado por llamada de 1 hora | ~1,4 s |
| Tamano del paquete | 137,39 MiB (`mlmodelc`) + 13,08 MiB (`tokenizer.json`) = 150,47 MiB |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está compilado para Core ML y se ejecuta en memoria unificada de Apple Silicon. El paquete ocupa 150,47 MiB en disco y una huella similar en memoria más las activaciones de la ventana de 1024 tokens.
- GPU recomendadas: Apple Neural Engine de Apple Silicon (verificado en Apple M4). No hay soporte declarado para GPU NVIDIA, AMD ni CPU x86 en este artefacto.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon y macOS 14+, y en dispositivos iOS 17+ compatibles con Neural Engine.
- Opciones de despliegue: Core ML (`MMBertDiscourse.mlmodelc`) con el `tokenizer.json` minimizado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 58,85 ms de mediana por ventana de 1024 tokens en Apple M4, aproximadamente 1,4 s por una hora de conversación, con 0 NaN/Inf y 0,99983 de similitud coseno media frente a PyTorch FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `smkrv/letopis-discourse-mmbert-small-int8-coreml` | no disponible (backbone mmBERT-small, 22 capas, 384 ocultos) | 1024 tokens por ventana | Segmentación discursiva multitarea en dispositivo | Apache 2.0 | Core ML, 150,47 MiB |
| `jhu-clsp/mmBERT-small` | no disponible en la informacion | no disponible | Encoder multilingüe de propósito general | MIT | Hugging Face, PyTorch |
| `Qwen/Qwen3-30B-A3B-Instruct-2507` | 30B totales, 3B activos (MoE) | no disponible | Generación y razonamiento multilingüe | Apache 2.0 | Hugging Face, usado aquí solo para generar datos sintéticos |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada. La comparación relevante es arquitectónica: el modelo de `smkrv` es un encoder discriminativo pequeño y especializado, mientras que `Qwen3-30B-A3B-Instruct-2507` es un modelo generativo MoE de gran tamaño empleado únicamente como generador de corpus sintético durante el entrenamiento.

## Limitaciones y advertencias

- Ventana fija de 1024 tokens: las conversaciones largas requieren segmentación en ventanas y agregación posterior (por ejemplo, la programación dinámica con sumas prefijas sobre `unit_emb`), lo que puede introducir errores en fronteras que cruzan ventanas.
- Modelo discriminativo: no genera texto, no soporta tool calling ni razonamiento multi-paso; cualquier resumen o respuesta debe producirlo otro componente.
- Riesgo de alucinación acotado pero presente en las cabezas extractivas: la extracción de títulos BIO y el enlazado pregunta-respuesta pueden producir spans o enlaces incorrectos, especialmente en transcripciones ASR ruidosas.
- Sesgos de dominio: el entrenamiento se apoya en AMI (reuniones), `ytseg-cc-by` (vídeo) y diálogos sintéticos generados por un LLM, por lo que el comportamiento en dominios muy distintos (conversación informal, jerga técnica, dialectos) no está verificado.
- Cobertura lingüística desigual: aunque se declaran 36 idiomas, los corpus reales son mayoritariamente inglés y ruso, con reuniones AMI traducidas y diálogos sintéticos para el resto; el rendimiento en idiomas de alfabetos poco representados (georgiano, armenio, griego) no está cuantificado.
- Dependencia de plataforma: el artefacto es exclusivamente Core ML para Apple Neural Engine en macOS 14+ e iOS 17+; no hay pesos GGUF ni safetensors publicados en este repositorio, por lo que no se puede desplegar en Linux, Windows o GPU NVIDIA sin reconvertir el backbone original.
- Licencia Apache 2.0 con atribuciones obligatorias: deben conservarse `LICENSE` y `NOTICE`, que citan AMI (CC-BY-4.0), `retkowski/ytseg-cc-by` (CC-BY-4.0), `mmBERT-small` (MIT) y Qwen3-30B-A3B-Instruct-2507 (Apache 2.0).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smkrv/letopis-discourse-mmbert-small-int8-coreml
- Backbone `mmBERT-small`: https://huggingface.co/jhu-clsp/mmBERT-small
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- Dataset `retkowski/ytseg-cc-by`: https://huggingface.co/datasets/retkowski/ytseg-cc-by
