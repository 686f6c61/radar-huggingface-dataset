# ridloabelian/turath-fiqh-embed-onnx

## Resumen

Turath Fiqh Embed v1 es un modelo de embeddings densos (feature-extraction) desarrollado por ridloabelian, afinado a partir de `intfloat/multilingual-e5-small` para recuperación de información (retrieval) sobre textos islámicos en tres idiomas: árabe, indonesio e inglés. El modelo está diseñado específicamente para dominios como Tafsir, hadices de Sahih al-Bujari y Sahih Muslim, fiqh contemporáneo (normativas DSN-MUI, AAOIFI, IIFA), dictámenes de las cuatro escuelas jurídicas (madhahib) y estándares indonesios de ZISWAF (PSAK 412 / 109).

La arquitectura es un transformer encoder de 12 capas con dimensión oculta de 384, derivado de XLM-R, que emplea pooling medio enmascarado y normalización L2. Incorpora representaciones Matryoshka, lo que permite truncar el vector de 384 a 256 o 128 dimensiones con pérdida de rendimiento controlada, y se distribuye tanto en safetensors (fp16) como en ONNX cuantizado a int8 (112,81 MB), con paridad casi exacta entre ambas versiones.

Su relevancia radica en que ofrece una mejora sustancial frente al modelo base en tareas de recuperación cross-lingüe especializada: por ejemplo, en recuperación de hadices (EN→AR) el MRR@10 pasa de 0,3755 a 0,9161, y en recuperación de suras del Corán (ID→AR) de 0,5977 a 0,9113. Con 117,65 millones de parámetros y licencia MIT, es un componente ligero y desplegable en CPU para pipelines RAG de contenido islámico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R, 12 capas, d=384), pooling medio enmascarado + normalización L2 |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`max_length=256`) |
| Tipos de cuantizacion | int8 (ONNX, `int8_qint8_per_channel_gather`), fp16 (safetensors), fp32 (ONNX) |
| Idiomas soportados | arabe (ar), indonesio (id), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16), ONNX (int8 y fp32), tokenizer SentencePiece |
| Dimensiones de embedding | 384 (completa), 256 (equilibrada), 128 (reducida), Matryoshka |
| Prefijos requeridos | `"query: "` para consultas, `"passage: "` para pasajes |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone `intfloat/multilingual-e5-small`, un transformer encoder de 12 capas con dimensión 384 y tokenizador XLM-R SentencePiece. Sobre él se aplica pooling medio enmascarado seguido de normalización L2 para producir embeddings densos. La innovación principal es el uso de representaciones Matryoshka (MRL) con dimensiones anidadas `[384, 256, 128]`, entrenadas de forma conjunta para que el truncamiento del vector (`emb[:, :d]` más re-normalización L2) mantenga una calidad de recuperación razonable.

El entrenamiento se realizó durante 3 épocas sobre 48.422 pares documento-disjuntos, con batch size 48 y la técnica WiSE-FT con `alpha=0.55`, alcanzando un valor compuesto de validación de 0,9313. Los conjuntos de datos empleados son `fiqh-muashir`, `indonesian-ziswaf-standards` y `dalil-citation-bench`, con particiones estrictas libres de fuga: splits del Corán disjuntos por sura (4915/714/607 ayats, 0 solapamiento de suras) y splits de Sahih al-Bujari y Muslim disjuntos por libro y matn (10763/1478/1163, 0 solapamiento de capítulos ni de matn árabe). Los benchmarks de evaluación zero-shot (`fiqh-muashir` con 59 fatwas, `turath-graph` con 18 problemas y 75 dictámenes de cuatro escuelas, e `indonesian-ziswaf-standards` con 153 registros PSAK/BWI) quedaron excluidos al 100 % del entrenamiento y la validación.

## Capacidades

- Generación de embeddings densos para recuperación semántica (retrieval) en árabe, indonesio e inglés.
- Recuperación cross-lingüe: consultas en indonesio o inglés que recuperan pasajes en árabe, y viceversa.
- Representaciones Matryoshka truncables a 384, 256 o 128 dimensiones para indexación con distintos compromisos de tamaño y calidad.
- Recuperación especializada en textos coránicos, tafsir, hadices (Sahih al-Bujari y Muslim), fiqh contemporáneo, dictámenes de las cuatro escuelas y estándares ZISWAF indonesios.
- Soporte de cuantización int8 en ONNX con paridad casi total respecto a fp32 (similitud coseno media de 0,998681).
- No soporta tool calling, agentes, visión ni audio: es un modelo exclusivamente de embeddings (feature-extraction).

## Casos de uso

- Motor de búsqueda semántica de hadices: indexar los corpus de Sahih al-Bujari y Muslim con vectores de 128 dimensiones y permitir consultas en inglés o indonesio que recuperen el matn árabe correspondiente, con MRR@10 superior a 0,87 en la evaluación del autor.
- RAG sobre fiqh contemporáneo: recuperar fatwas y normativas (DSN-MUI, AAOIFI, IIFA) relevantes para una consulta del usuario antes de pasarlas a un LLM generador, aprovechando el rendimiento zero-shot en `fiqh-muashir` (MRR@10 de 0,8054 en AR→ID).
- Asistente de estudio del Corán con tafsir: dada una pregunta en indonesio sobre un versículo, recuperar el ayat árabe y los pasajes de tafsir asociados mediante recuperación cross-lingüe.
- Comparación de dictámenes entre escuelas jurídicas: indexar el grafo `turath-graph` (75 dictámenes de cuatro madhahib) y recuperar las posturas de cada escuela para un problema dado, con MRR@10 de 0,9306 en ID→EN.
- Cumplimiento normativo ZISWAF en Indonesia: buscar correspondencias entre registros PSAK/BWI y textos fuente para auditoría o documentación, con recuperación zero-shot sobre 153 registros.
- Citación de dalil primario: localizar la fuente árabe primaria (versículo o hadiz) que respalda una fatwa en indonesio, una tarea difícil (MRR@10 de 0,2501) pero con mejora clara frente al modelo base (0,1625).
- Despliegue en CPU para servicios de bajo coste: gracias a la latencia de 1,63 ms p50 por consulta y 20,92 ms para batch de 16 en ONNX Runtime CPU, es viable en entornos sin GPU.

## Benchmarks y rendimiento

Resultados del autor en la comparación a 384 dimensiones (MRR@10; R@5 para la columna INT8):

| Benchmark | E5-Small base | Fine-tuned FP32 | INT8 ONNX | Mejora vs base | R@5 INT8 |
|---|---:|---:|---:|---:|---:|
| Corán, sura reservada (ID→AR) | 0,5977 | 0,9113 | 0,9109 | +0,3132 | 0,9654 |
| Corán, sura reservada (EN→AR) | 0,6131 | 0,8848 | 0,8856 | +0,2725 | 0,9341 |
| Corán, tafsir reservado (ID→AR) | 0,1005 | 0,2186 | 0,2172 | +0,1167 | 0,3147 |
| Sahih Bujari/Muslim, libro reservado (EN→AR) | 0,3755 | 0,9161 | 0,9158 | +0,5403 | 0,9738 |
| Sahih Bujari/Muslim, libro reservado (ID→AR) | 0,3354 | 0,8505 | 0,8444 | +0,5090 | 0,9033 |
| Zero-shot `fiqh-muashir` (AR→ID) | 0,8071 | 0,8033 | 0,8054 | -0,0017 | 0,9322 |
| Zero-shot `fiqh-muashir` (EN→ID) | 0,7841 | 0,7954 | 0,7963 | +0,0122 | 0,9492 |
| Zero-shot `fiqh-muashir` cross-authority | 0,7968 | 0,8340 | 0,8442 | +0,0474 | 0,8605 |
| Zero-shot `fiqh-muashir` (fatwa ID→dalil árabe) | 0,1625 | 0,2545 | 0,2501 | +0,0876 | 0,1794 |
| Zero-shot `turath-graph` (ID→EN) | 0,9444 | 0,9583 | 0,9306 | -0,0138 | 0,8889 |
| Zero-shot `turath-graph` (AR→ID) | 0,9153 | 0,9306 | 0,9028 | -0,0125 | 0,6667 |
| Zero-shot `indonesian-ziswaf-standards` | 0,2135 | 0,2890 | 0,2852 | +0,0717 | 0,3819 |

Resultados con truncamiento Matryoshka a 128 dimensiones (MRR@10; última columna a 256 dimensiones INT8):

| Benchmark | Base 128d | FP32 128d | INT8 128d | Mejora 128d | INT8 256d |
|---|---:|---:|---:|---:|---:|
| Corán, sura reservada (ID→AR) | 0,4649 | 0,8832 | 0,8819 | +0,4170 | 0,9119 |
| Corán, sura reservada (EN→AR) | 0,4677 | 0,8524 | 0,8493 | +0,3816 | 0,8768 |
| Corán, tafsir reservado (ID→AR) | 0,0535 | 0,1667 | 0,1680 | +0,1145 | 0,2068 |
| Sahih Bujari/Muslim, libro reservado (EN→AR) | 0,1893 | 0,8774 | 0,8748 | +0,6855 | 0,9165 |
| Sahih Bujari/Muslim, libro reservado (ID→AR) | 0,1838 | 0,7926 | 0,7896 | +0,6058 | 0,8317 |
| Zero-shot `fiqh-muashir` (AR→ID) | 0,5848 | 0,6792 | 0,6745 | +0,0897 | 0,7346 |
| Zero-shot `fiqh-muashir` (EN→ID) | 0,5895 | 0,6849 | 0,6757 | +0,0862 | 0,7599 |
| Zero-shot `fiqh-muashir` cross-authority | 0,6950 | 0,7767 | 0,7706 | +0,0756 | 0,8163 |
| Zero-shot `fiqh-muashir` (fatwa ID→dalil árabe) | 0,0623 | 0,1366 | 0,1352 | +0,0729 | 0,1737 |
| Zero-shot `turath-graph` (ID→EN) | 0,8352 | 0,8907 | 0,8889 | +0,0537 | 0,9213 |
| Zero-shot `turath-graph` (AR→ID) | 0,7870 | 0,9074 | 0,9259 | +0,1389 | 0,8722 |
| Zero-shot `indonesian-ziswaf-standards` | 0,2403 | 0,2780 | 0,2732 | +0,0329 | 0,3036 |

Datos adicionales de paridad y latencia aportados por el autor: 0 discrepancias de IDs de token entre SentencePiece y AutoTokenizer; diferencia máxima absoluta PyTorch FP32 vs ONNX FP32 de 2,80e-07; invariancia de padding ONNX FP32 de 9,00e-08; similitud coseno media ONNX FP32 vs INT8 de 0,998681; latencia en CPU ONNX Runtime de 1,63 ms p50 por consulta y 20,92 ms para batch de 16.

## Requisitos de hardware

- VRAM estimada: muy reducida; el ONNX int8 ocupa 112,81 MB y el safetensors fp16 224,43 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime. Cualquier GPU moderna (RTX 3060 o superior, A100, H100) acelera el throughput, pero no es necesaria.
- Cabe en GPU consumer: sí, en todas; incluso en sistemas integrados o de gama baja.
- Opciones de despliegue: ONNX Runtime (formato principal, con ejemplo `inference_example.py`), y por derivación del backbone, frameworks compatibles con sentence-transformers/transformers cargando el safetensors fp16.
- Latencia y throughput: 1,63 ms p50 por consulta y 20,92 ms para batch de 16 en CPU con ONNX Runtime, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---|---|---|---|
| Turath Fiqh Embed v1 | 117,65 M | 256 | ar, id, en | MIT | Especializado en textos islámicos; Matryoshka 384/256/128; ONNX int8 |
| intfloat/multilingual-e5-small (base) | 117,65 M | 512 | multilingüe | MIT | Modelo generalista; mismo backbone; rendimiento muy inferior en los benchmarks del autor |
| intfloat/multilingual-e5-base | no disponible en la informacion | no disponible | multilingüe | MIT | Alternativa de mayor tamano de la misma familia; sin datos comparativos en la informacion disponible |
| Otros embeddings especializados en árabe islámico | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas en la informacion proporcionada |

## Limitaciones y advertencias

- Ventana de contexto limitada a 256 tokens: los pasajes largos deben trocearse, lo que puede perder coherencia en textos extensos como libros de fiqh.
- El rendimiento en la tarea de citación de dalil primario desde fatwa en indonesio es bajo (MRR@10 de 0,2501 a 384d), por lo que no es fiable como único mecanismo para esa tarea.
- En algunas tareas zero-shot (`turath-graph` y `fiqh-muashir` AR→ID) el afinamiento no mejora al modelo base o lo empeora ligeramente; conviene validar en el dominio concreto antes de desplegar.
- El truncamiento a 128 dimensiones degrada notablemente tareas difíciles (tafsir, citación de dalil, ZISWAF), con MRR@10 en torno a 0,13-0,27; usar 384 dimensiones cuando la precisión sea crítica.
- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre corpus islámicos concretos puede reflejar la selección doctrinal y normativa de esos datasets (por ejemplo, normativa indonesia DSN-MUI y PSAK).
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los sistemas RAG que lo usen pueden recuperar pasajes irrelevantes; se recomienda umbral de similitud y reranking.
- Licencia MIT: permite uso comercial, pero el autor menciona "Intended Use & Governance Boundaries" en la model card; conviene revisar las condiciones de gobernanza indicadas.
- Requiere el uso estricto de los prefijos `"query: "` y `"passage: "`; omitirlos degrada la calidad de recuperación.
- El modelo solo cubre árabe, indonesio e inglés; otros idiomas no están soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/turath-fiqh-embed-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset `fiqh-muashir`: https://huggingface.co/datasets/ridloabelian/fiqh-muashir
- Dataset `indonesian-ziswaf-standards`: https://huggingface.co/datasets/ridloabelian/indonesian-ziswaf-standards
- Dataset `dalil-citation-bench`: https://huggingface.co/datasets/ridloabelian/dalil-citation-bench
