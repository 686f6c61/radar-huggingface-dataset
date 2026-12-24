# tkhshtsh0917/muscari-ja-310m-vocab

## Resumen

muscari-ja-310m-vocab es un modelo de recuperación dispersa aprendida (learned sparse retrieval) para japonés, desarrollado por tkhshtsh0917 dentro del toolkit muscari. Convierte consultas y documentos en vectores dispersos cuyas dimensiones corresponden a los 102.400 tokens del vocabulario del codificador, al estilo SPLADE, de modo que las representaciones resultantes se indexan directamente en un índice invertido (por ejemplo, un índice de impacto en Lucene). El modelo se construye sobre el codificador cl-nagoya/ruri-v3-pt-310m (315 millones de parámetros) al que se le añade la cabeza de sbintuitions/modernbert-ja-310m antes del entrenamiento.

El modelo es relevante porque ofrece un recuperador disperso en japonés con peso de 315 millones de parámetros, entrenado sin filas derivadas de MS MARCO y con conjuntos de datos que no prohíben el uso comercial, lo que facilita su adopción en producción. Según la model card, su media de nDCG@10 en las 16 tareas de JMTEB-lite es de 0,760 con textos de 512 tokens y de 0,782 con 8.192 tokens, cifras ligeramente superiores a las del modelo denso cl-nagoya/ruri-v3-310m (0,757 y 0,776 respectivamente, con una ejecución cada uno).

El modelo se distribuye bajo licencia Apache 2.0, soporta entradas largas de hasta 8.192 tokens y está pensado para ser usado con la librería sentence-transformers a través de las utilidades de muscari.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT (cl-nagoya/ruri-v3-pt-310m) con cabeza de enmascarado de sbintuitions/modernbert-ja-310m; recuperación dispersa estilo SPLADE |
| Parametros totales | 315.304.960 (según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens por defecto; entrenado a 256 tokens; lectura configurable hasta 8.192 tokens mediante `model.max_seq_length` |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documenta cuantización) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 1,3 GB) |

## Arquitectura y entrenamiento

La arquitectura parte del codificador cl-nagoya/ruri-v3-pt-310m, que no dispone de cabeza de modelo de lenguaje propia. Antes del entrenamiento se le añade la cabeza de sbintuitions/modernbert-ja-310m, que comparte tokenizador con el codificador. Sobre esa base, el modelo produce representaciones dispersas: cada dimensión del vector corresponde a uno de los 102.400 tokens del vocabulario, con los logits desplazados y se conservan 16 pesos por posición tras la operación SPARSEUP, siguiendo el esquema de SPLADE.

El entrenamiento se realizó con el toolkit muscari en el commit 5e960b8 (entre las versiones 0.1.2 y 0.1.3), a 256 tokens por texto. Los conjuntos de datos de ajuste fino son cl-nagoya/ruri-v3-dataset-ft, hpprc/mqa-ja y hotchpotch/JFWIR, sin filas derivadas de MS MARCO. La model card indica que estos conjuntos no prohíben el uso comercial. Se usan los prompts `検索クエリ: ` y `検索文書: `, registrados como `query` y `document`, y la similitud se calcula mediante producto escalar. Existe un modelo hermano, tkhshtsh0917/muscari-ja-310m-sae, con las mismas filas, pérdida, pasos y tasa de aprendizaje, cuyas dimensiones son los latentes de un autoencoder disperso.

## Capacidades

- Recuperación dispersa de información en japonés: genera vectores de 102.400 dimensiones con pesos interpretables por token, aptos para índices invertidos.
- Codificación diferenciada de consultas y documentos mediante los métodos `encode_query` y `encode_document`, que añaden los prompts correspondientes.
- Similitud por producto escalar entre consultas y documentos.
- Soporte de entradas largas: entrenado a 256 tokens, puede leer hasta 8.192 tokens configurando `model.max_seq_length`.
- Recorte de vectores en tiempo de búsqueda para reducir costes: por ejemplo, `max_active_dims=64` para consultas y `max_active_dims=256` para documentos.
- Integración con sentence-transformers a través de `load_model` de muscari, sin necesidad de `trust_remote_code`; también es compatible con text-embeddings-inference.
- Compatibilidad con motores de búsqueda basados en índices de impacto, como Lucene, según la guía de la documentación de muscari.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; el modelo es exclusivamente un codificador para feature-extraction.

## Casos de uso

- Búsqueda de preguntas frecuentes gubernamentales en japonés: indexación dispersa de las entradas de JaGovFaqs con un índice invertido y recuperación rápida de respuestas candidatas. Es un escenario realista aunque la model card señala que es uno de los puntos más débiles frente al modelo denso ruri-v3-310m.
- Recuperación de documentos largos: codificación de documentos de hasta 8.192 tokens y búsqueda en colecciones como MultiLongDoc (donde el modelo obtiene 0,538 frente a 0,440 de ruri-v3-310m). Adecuado para informes, artículos o normativas extensas.
- Búsqueda en artículos científicos japoneses: indexación de títulos y resúmenes (tareas del NLP Journal incluidas en JMTEB-lite) para un buscador interno de publicaciones.
- Atención al cliente y buscadores internos: el procesamiento de consultas en unos 19 ms en RTX 4090 y la búsqueda en 4,4 ms de media sobre 105.064 documentos de MIRACL Lite en un solo hilo de CPU permiten pipelines de recuperación de baja latencia en producción.
- Reordenación (reranking) de resultados: uso como codificador de pares consulta-documento en tareas de reranking (ESCI, JQaRA, JaCWIR, MIRACL, MultiLongDoc), integrándolo tras un recuperador inicial.
- Reducción de costes de almacenamiento del índice: recorte de vectores a 64 pesos por consulta y 256 por documento (con una pérdida de hasta 0,054 nDCG@10) para reducir el tamaño del índice de impacto cuando el presupuesto de memoria es limitado.
- Estudio comparativo de cabezas dispersas: el modelo hermano muscari-ja-310m-sae permite comparar dimensiones basadas en vocabulario frente a latentes de autoencoder disperso con el mismo presupuesto de entrenamiento.

## Benchmarks y rendimiento

La model card proporciona medias de nDCG@10 sobre las tareas de JMTEB-lite (11 tareas de recuperación y 5 de reranking), con una ejecución por configuración.

| Métrica | muscari-ja-310m-vocab (512 tokens) | muscari-ja-310m-vocab (8.192 tokens) | cl-nagoya/ruri-v3-310m (denso, 512 tokens) | cl-nagoya/ruri-v3-310m (denso, 8.192 tokens) |
|---|---|---|---|---|
| Media nDCG@10 en 16 tareas | 0,760 | 0,782 | 0,757 | 0,776 |
| MultiLongDoc (8.192 tokens) | no disponible | 0,538 | no disponible | 0,440 |

Otros datos de rendimiento publicados:

| Medida | Valor |
|---|---|
| Latencia de búsqueda (100 mejores de MIRACL Lite, 105.064 documentos, índice de impacto Lucene, 1 hilo de CPU, consulta ya codificada) | 4,4 ms de media (japanese-splade-v2: 1,9 ms) |
| Latencia de búsqueda con vectores recortados a 64/256 pesos | 2,8 ms (coste de hasta 0,054 nDCG@10) |
| Codificación de consulta en RTX 4090 | aproximadamente 19 ms |
| Codificación de consulta en CPU | entre 132 y 340 ms |

No se han publicado resultados detallados por tarea en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 315 millones de parámetros en safetensors, el modelo ocupa aproximadamente 1,3 GB en precisión completa según el tamaño del repositorio; no se documentan cuantizaciones.
- GPU recomendadas: la model card solo menciona la RTX 4090 como referencia de latencia (unos 19 ms por consulta). No se mencionan A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, con 315 millones de parámetros el modelo cabe en GPU de consumo (la RTX 4090 es el único ejemplo documentado).
- Opciones de despliegue: sentence-transformers con muscari (`load_model`), `SparseEncoder` con `trust_remote_code=True` (con muscari instalado), text-embeddings-inference (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub) e índices de impacto en Lucene para búsqueda. No se menciona vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: codificación de consulta de unos 19 ms en RTX 4090 y de 132 a 340 ms en CPU; búsqueda de 4,4 ms por consulta de media en un hilo de CPU como referencia. El throughput no se documenta.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (media nDCG@10, 16 tareas JMTEB-lite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tkhshtsh0917/muscari-ja-310m-vocab | Disperso (vocabulario) | 315 M | 512 por defecto, hasta 8.192 | 0,760 (512 tokens) / 0,782 (8.192) | Apache 2.0 | Hugging Face, toolkit muscari |
| cl-nagoya/ruri-v3-310m | Denso | No disponible en la información | Hasta 8.192 (según la comparación de la model card) | 0,757 / 0,776 | No disponible en la información | Hugging Face (base de la comparativa) |
| tkhshtsh0917/muscari-ja-310m-sae | Disperso (autoencoder) | No disponible | No disponible | No disponible | No disponible | Hugging Face, modelo hermano con mismos datos y entrenamiento |
| japanese-splade-v2 | Disperso | No disponible | No disponible | No disponible; la model card lo cita como más rápido en búsqueda (1,9 ms frente a 4,4 ms) | No disponible | No disponible |

Puntos de comparación con ruri-v3-310m: muscari es ligeramente superior en la media de las 16 tareas, pero la model card indica que ruri-v3-310m va por delante en JaGovFaqs y Mintaka. Frente a japanese-splade-v2, este último va por delante en Mr. TyDi y MIRACL.

## Limitaciones y advertencias

- Modelo monolingüe en japonés: no se documentan capacidades en otros idiomas.
- Puntos débiles documentados: JaGovFaqs y Mintaka, donde el modelo denso ruri-v3-310m es superior; Mr. TyDi y MIRACL, donde japanese-splade-v2 es superior.
- El recorte de vectores en búsqueda (64 pesos por consulta y 256 por documento) puede reducir el nDCG@10 hasta en 0,054.
- El método de carga estándar requiere muscari instalado (`pip install "muscari[retrieval]>=1.0,<2"`); sin muscari, sentence-transformers rechaza la carpeta, y el uso de `SparseEncoder` con `trust_remote_code=True` habilita la ejecución de código remoto del tokenizador y la configuración.
- Las versiones de muscari 0.1.x necesitan cargar los archivos con la revisión `muscari-0.1`, ya que la configuración de la cabeza se guardó con los nombres de muscari 0.2.
- Las cifras de JMTEB-lite son medias con una única ejecución por configuración, no promedios de varias semillas.
- El tokenizer.json del repositorio ya no recorta los textos a 256 tokens (se eliminó en la actualización para muscari 0.2.1); las herramientas que lean ese archivo directamente pueden comportarse de forma distinta.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de recuperación, no genera texto y no aplica el riesgo de alucinación generativa, pero sí el de recuperar documentos irrelevantes.
- La license Apache 2.0 permite uso comercial, pero no se incluye información sobre garantías ni sobre el origen detallado de los datos de ajuste fino más allá de que no derivan de MS MARCO.

## Enlaces

- Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Modelo hermano: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Repositorio del toolkit muscari: https://github.com/tkhshtsh0917/muscari
- Documentación de muscari: https://tkhshtsh0917.github.io/muscari/
- Guía de búsqueda con motor: https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Paquete en PyPI: https://pypi.org/project/muscari/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Conjuntos de datos: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft, https://huggingface.co/datasets/hpprc/mqa-ja, https://huggingface.co/datasets/hotchpotch/JFWIR
- Cabecera de referencia (tokenizador compartido): https://huggingface.co/sbintuitions/modernbert-ja-310m
