# tkhshtsh0917/muscari-ja-310m-vocab

## Resumen

muscari-ja-310m-vocab es un modelo de recuperación dispersa aprendida (learned sparse retrieval) para japonés, desarrollado por tkhshtsh0917 y entrenado con el toolkit muscari. Convierte consultas y documentos en vectores dispersos de 102.400 dimensiones, una por cada token del vocabulario del encoder, al estilo SPLADE, de modo que las representaciones son directamente indexables en un índice invertido (por ejemplo, Lucene con impact scoring).

El modelo parte del encoder cl-nagoya/ruri-v3-pt-310m (315M parámetros, familia ModernBERT) y le añade una cabeza de predicción de pesos por token, inicializada con la cabeza de sbintuitions/modernbert-ja-310m, que comparte tokenizador. Se entrenó sobre unas 330.078 filas de QA en japonés, FAQ web y páginas web con consultas sintéticas, con prompts de consulta y documento heredados de ruri-v3.

Su relevancia práctica radica en que iguala a un modelo denso del mismo tamaño en recuperación y reranking (nDCG@10 medio de 0,782 en JMTEB-lite a 8.192 tokens frente a 0,776 de ruri-v3-310m) manteniendo la interpretabilidad y la eficiencia de un índice invertido disperso, con búsquedas de pocos milisegundos por consulta en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (cl-nagoya/ruri-v3-pt-310m) con cabeza de recuperación dispersa tipo SPLADE |
| Parametros totales | 315.304.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por defecto; configurable hasta 8.192 con `model.max_seq_length`; entrenado con 256 tokens por texto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente el checkpoint cl-nagoya/ruri-v3-pt-310m de 315M parámetros, al que se le acopla una cabeza que proyecta las representaciones de cada posición sobre el vocabulario de 102.400 tokens del tokenizador. Los logits se desplazan y se retienen los 16 pesos mayores por posición tras aplicar SPARSEUP, produciendo un vector disperso cuyas dimensiones son legibles (cada dimensión corresponde a un token). La similitud se calcula por producto escalar. Como ruri-v3-pt-310m carece de cabeza de lenguaje propia, se injertó la de sbintuitions/modernbert-ja-310m, que comparte tokenizador, antes del entrenamiento.

El entrenamiento se realizó en una sola pasada con el toolkit muscari (commit 5e960b8) sobre 330.078 filas tras filtrar falsos negativos, procedentes de 352.000 filas iniciales con consulta, positivo y cuatro negativos muestreados por fuente con semilla 42: 4 partes de QA sobre Wikipedia, 3 partes de FAQ web y 3 partes de páginas web con consultas sintéticas. El dataset resultante combina cl-nagoya/ruri-v3-dataset-ft, hpprc/mqa-ja y hotchpotch/JFWIR (documentos truncados a 2.000 caracteres). Se registraron los prompts `検索クエリ: ` y `検索文書: ` como `query` y `document`. Existe un modelo hermano, tkhshtsh0917/muscari-ja-310m-sae, entrenado con las mismas filas, pérdida, pasos y tasa de aprendizaje pero con dimensiones de otro tipo (SAE), para comparar ambas cabezas.

## Capacidades

- Recuperación dispersa aprendida en japonés: genera vectores dispersos indexables en un índice invertido (impact scoring en Lucene).
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`) con prompts específicos.
- Similitud por producto escalar entre consultas y documentos.
- Recorte de vectores en tiempo de búsqueda mediante `max_active_dims` (por ejemplo, 64 pesos por consulta y 256 por documento).
- Soporte de entradas largas: hasta 8.192 tokens configurando `model.max_seq_length` (entrenado a 256).
- Carga sin `trust_remote_code` usando `load_model` de muscari.
- Integración con Sentence Transformers y con Text Embeddings Inference (etiqueta `text-embeddings-inference`).
- No es un modelo generativo: no hace tool calling, ni razonamiento multi-paso, ni visión, ni audio.

## Casos de uso

- Motor de búsqueda documental en japonés: el modelo indexa documentos como vectores dispersos en Lucene y recupera con impacto; con 105.064 documentos de MIRACL Lite la búsqueda tarda 4,4 ms por consulta en un hilo de CPU, lo que permite servir búsquedas de baja latencia sin GPU en la fase de retrieval.
- Búsqueda en bases de conocimiento corporativas: al ser las dimensiones tokens legibles del vocabulario, se puede inspeccionar qué términos activa cada documento, lo que facilita depuración y control de calidad en despliegues empresariales.
- Recuperación aumentada (RAG) sobre corpus largos: admite hasta 8.192 tokens por documento y obtiene 0,538 de nDCG@10 en MLDR frente a 0,440 del denso ruri-v3-310m, adecuado para artículos y páginas extensas.
- Reranking de resultados: con nDCG@10 medio de 0,782 en JMTEB-lite (16 tareas) a 8.192 tokens, puede usarse como reranker disperso sobre candidatos recuperados por un primer estadio.
- Búsqueda con presupuesto de memoria reducido: recortando a 64 pesos por consulta y 256 por documento se mantiene la latencia en 2,8 ms con una pérdida de hasta 0,054 nDCG@10, útil en entornos con índices muy grandes.
- Preguntas frecuentes y atención al cliente en japonés: entrenado con FAQ web y QA de Wikipedia, es adecuado para emparejar preguntas de usuarios con respuestas canónicas en un índice de FAQ.
- Despliegue en CPU para servicios internos: la codificación de consultas tarda entre 132 y 340 ms en CPU (unos 19 ms en RTX 4090), viable para volúmenes moderados sin infraestructura GPU.

## Benchmarks y rendimiento

| Benchmark | muscari-ja-310m-vocab | cl-nagoya/ruri-v3-310m (denso) | Notas |
|---|---|---|---|
| JMTEB-lite retrieval y reranking (media nDCG@10, 16 tareas, 8.192 tokens) | 0,782 | 0,776 | Una ejecución cada uno |
| JMTEB-lite (media nDCG@10, 512 tokens por defecto) | 0,760 | No disponible | |
| MLDR (nDCG@10) | 0,538 | 0,440 | |
| Latencia de búsqueda (MIRACL Lite, 105.064 docs, Lucene, 1 hilo CPU, top 100) | 4,4 ms/consulta | No disponible | japanese-splade-v2: 1,9 ms; vectores recortados 64/256: 2,8 ms |
| Codificación de consulta | ~19 ms en RTX 4090; 132-340 ms en CPU | No disponible | |
| Recorte de vectores (64/256 pesos) | Hasta 0,054 nDCG@10 menos | No disponible | |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 315M parámetros en safetensors (repo de 1,3 GB) se puede inferir en GPU consumer con holgura, pero no se publican cifras exactas de VRAM.
- GPU recomendadas: RTX 4090 citada por el autor para codificación de consultas (~19 ms); no se especifican A100/H100.
- Cabe en GPU consumer: sí, por tamaño de parámetros; el autor reporta uso en RTX 4090.
- Opciones de despliegue: Sentence Transformers, muscari (`load_model` o `SparseEncoder`), Text Embeddings Inference (etiqueta del repo), índice invertido Lucene para la búsqueda.
- Latencia y throughput: búsqueda 4,4 ms/consulta en CPU (1 hilo); codificación ~19 ms/consulta en RTX 4090 y 132-340 ms en CPU. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| muscari-ja-310m-vocab | Disperso (SPLADE, dims = vocabulario) | 315M | 512 por defecto, hasta 8.192 | JMTEB-lite 0,782 (8k); MLDR 0,538 | Apache 2.0 | Hugging Face |
| cl-nagoya/ruri-v3-310m | Denso | ~310M | No disponible (el autor lo evalúa a 8.192) | JMTEB-lite 0,776 (8k); MLDR 0,440 | No disponible | Hugging Face |
| japanese-splade-v2 | Disperso | No disponible | No disponible | Búsqueda 1,9 ms/consulta | No disponible | No disponible |
| tkhshtsh0917/muscari-ja-310m-sae | Disperso con dimensiones SAE | 315M | Igual que el modelo base | Mismo entrenamiento que muscari-ja-310m-vocab | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Puntos débiles declarados por el autor: JaGovFaqs y Mintaka, donde el denso ruri-v3-310m es superior; Mr. TyDi y MIRACL, donde japanese-splade-v2 va por delante.
- El recorte de vectores a 64/256 pesos puede costar hasta 0,054 nDCG@10.
- Solo japonés: no hay soporte multilingüe.
- Los resultados de JMTEB-lite provienen de una única ejecución por modelo, sin intervalos de confianza.
- Riesgo de falsos negativos en el entrenamiento mitigado con filtrado, pero no se detalla el método ni su impacto residual.
- La carga requiere el paquete muscari (o `trust_remote_code=True`); sin él, Sentence Transformers rechaza la carpeta. Los ajustes de la cabeza usan nombres de muscari 0.2; con 0.1.x hay que cargar la revisión `muscari-0.1`.
- El `tokenizer.json` del repo ya no trunca a 256 tokens; las herramientas que lo lean directamente deben fijar su propio límite.
- No es un modelo generativo: no sirve para respuestas, resumen ni razonamiento, solo para representación y recuperación.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar las licencias de los datasets de entrenamiento (la model card se corta en la tabla de licencias por fuente).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- Modelo hermano (SAE): https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Toolkit muscari (repositorio): https://github.com/tkhshtsh0917/muscari
- Documentación de muscari: https://tkhshtsh0917.github.io/muscari/
- Guía de motor de búsqueda: https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Paquete PyPI: https://pypi.org/project/muscari/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Datasets: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft, https://huggingface.co/datasets/hpprc/mqa-ja, https://huggingface.co/datasets/hotchpotch/JFWIR
