# tkhshtsh0917/muscari-ja-310m-sae

## Resumen

muscari-ja-310m-sae es un recuperador disperso (sparse retriever) para japones construido sobre el encoder denso cl-nagoya/ruri-v3-pt-310m (315M parametros). En lugar de usar las dimensiones del vocabulario como en SPLADE, sus dimensiones son los 65.536 latentes de un sparse autoencoder (SAE) entrenado sobre el encoder, de los cuales se excluyen 27 por estar activos en mas de la mitad de los documentos de entrenamiento. El resultado es un vector disperso apto para indices invertidos (impact index en Lucene) que compite con recuperadores densos.

El modelo lo desarrolla tkhshtsh0917 y se entrena con su propia herramienta, muscari, sobre 330.078 filas de QA japones, FAQ web y paginas web con consultas sinteticas. Su relevancia actual radica en que demuestra que una representacion dispersa basada en latentes de SAE puede igualar a un modelo denso en recuperacion y reranking japones (nDCG@10 medio de 0,785 frente a 0,776 de ruri-v3-310m en JMTEB-lite a 8.192 tokens) manteniendo latencias de busqueda de milisegundos y permitiendo recortar vectores con perdida minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, heredado de ruri-v3-pt-310m) + cabeza de pooling con sparse autoencoder |
| Parametros totales | 314.611.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens maximo; 512 por defecto; entrenado a 256 tokens por texto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte del encoder denso cl-nagoya/ruri-v3-pt-310m, de arquitectura ModernBERT con 315M parametros. Sobre sus representaciones se aplica un sparse autoencoder con 65.536 latentes (el encoder del SAE, tkhshtsh0917/ruri-v3-pt-310m-sae-65k, se almacena dentro del propio modelo en `1_SAEPooling/model.safetensors` y no se modifica durante el entrenamiento). La similitud se calcula por producto escalar y se usan los prompts `検索クエリ: ` y `検索文書: `, registrados como `query` y `document`, los mismos que los modelos ruri-v3.

El entrenamiento se realizo con muscari (commit 5e960b8) sobre 330.078 filas de QA japones, FAQ web y paginas web con consultas sinteticas, con el SAE congelado. Las filas constan de consulta, positivo y cuatro negativos muestreados al azar por fuente con semilla 42: 352.000 filas en total, con proporcion 4 partes de QA de Wikipedia, 3 de FAQ web y 3 de paginas web, tras aplicar un filtro de falsos negativos. Existe un modelo hermano, tkhshtsh0917/muscari-ja-310m-vocab, entrenado con las mismas filas, perdida, pasos y tasa de aprendizaje para comparar dimensiones de vocabulario frente a latentes de SAE.

## Capacidades

- Generacion de representaciones dispersas para recuperacion de informacion y reranking en japones.
- Codificacion diferenciada de consultas y documentos mediante prompts dedicados (`query` y `document`).
- Recorte de vectores en tiempo de busqueda: mantener los 64 pesos mayores de una consulta y los 256 mayores de un documento reduce el nDCG@10 como maximo 0,005 en los conjuntos evaluados.
- Soporte de entradas largas: entrenado a 256 tokens pero leido hasta 8.192 mediante `model.max_seq_length`.
- Carga sin `trust_remote_code` usando `load_model` de muscari.
- Compatible con indices invertidos de tipo impact index (Lucene).
- No dispone de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Busqueda empresarial en japones: indexar documentacion interna como vectores dispersos en un motor invertido y consultar con `encode_query`, aprovechando la latencia de 2,4 ms por consulta sobre 105.064 documentos de MIRACL Lite en un hilo de CPU.
- Recuperacion en corpus largos: articulos o informes de hasta 8.192 tokens, donde el modelo obtiene 0,562 en MLDR frente a 0,440 de ruri-v3-310m.
- Reranking de resultados: usar el producto escalar entre consulta y candidatos para reordenar las salidas de un primer recuperador, con rendimiento comparable a un modelo denso en JMTEB-lite.
- Sistemas de busqueda con presupuesto de memoria reducido: recortar los vectores a 64 pesos por consulta y 256 por documento para reducir el tamano del indice con una perdida de calidad inferior a 0,005 de nDCG@10.
- FAQ y atencion al cliente: el entrenamiento incluye FAQ web japonesas, lo que lo hace adecuado para emparejar preguntas de usuarios con respuestas predefinidas en un indice invertido.
- Pipelines de evaluacion y recuperacion via text-embeddings-inference: el modelo esta etiquetado como `text-embeddings-inference` y `endpoints_compatible`, por lo que puede desplegarse como endpoint de extraccion de caracteristicas.

## Benchmarks y rendimiento

| Conjunto / metrica | muscari-ja-310m-sae | Referencia |
|---|---|---|
| JMTEB-lite retrieval y reranking, nDCG@10 medio (16 tareas, 8.192 tokens) | 0,785 | 0,776 (cl-nagoya/ruri-v3-310m, 8.192) |
| JMTEB-lite, nDCG@10 medio (512 tokens, por defecto) | 0,760 | no disponible |
| MLDR | 0,562 | 0,440 (ruri-v3-310m) |
| Latencia de busqueda (MIRACL Lite, 105.064 docs, impact index Lucene, 1 hilo CPU) | 2,4 ms por consulta (2,0 ms con vectores recortados) | 1,9 ms (japanese-splade-v2) |
| Latencia de codificacion de consulta | ~18 ms en RTX 4090; 118-302 ms en CPU | no disponible |

Puntos debiles declarados por el autor: JaGovFaqs y Mintaka, donde ruri-v3-310m va por delante, y Mr. TyDi y MIRACL, donde japanese-splade-v2 es superior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 315M parametros en fp16 el peso ocupa aproximadamente 0,6 GB, mas el SAE almacenado en `1_SAEPooling/model.safetensors` (el repositorio completo pesa 1,5 GB).
- GPU recomendadas: el autor reporta ~18 ms por consulta en una RTX 4090; no se indican datos para A100 o H100.
- Cabe en GPU de consumo: si, con 315M parametros es apto para GPUs de consumo como la RTX 4090 citada; no se especifican modelos inferiores.
- Opciones de despliegue: muscari (`load_model`), Sentence Transformers (`SparseEncoder`), text-embeddings-inference y endpoints compatibles segun las etiquetas del Hub.
- Latencia y throughput: 2,4 ms por consulta en busqueda sobre 105.064 documentos en un hilo de CPU; 118-302 ms de codificacion en CPU y ~18 ms en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Rendimiento JMTEB-lite (nDCG@10 medio) | Licencia |
|---|---|---|---|---|---|
| muscari-ja-310m-sae | 315M | 8.192 | Disperso (latentes SAE) | 0,785 a 8.192; 0,760 a 512 | Apache 2.0 |
| cl-nagoya/ruri-v3-310m | no disponible | no disponible | Denso | 0,776 a 8.192 | no disponible |
| japanese-splade-v2 | no disponible | no disponible | Disperso (vocabulario) | no disponible en JMTEB-lite; mejor en Mr. TyDi y MIRACL | no disponible |
| muscari-ja-310m-vocab | no disponible | no disponible | Disperso (vocabulario) | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues declaradas.
- El autor reconoce debilidad frente a ruri-v3-310m en JaGovFaqs y Mintaka, y frente a japanese-splade-v2 en Mr. TyDi y MIRACL.
- Entrenado a 256 tokens por texto; las lecturas por encima de esa longitud (hasta 8.192) son extrapolacion, aunque evaluada con buenos resultados en MLDR.
- Requiere la libreria muscari para cargarse sin `trust_remote_code`; sin ella, Sentence Transformers rechaza la carpeta. Con muscari 0.1.x hay que cargar la revision `muscari-0.1`.
- El `tokenizer.json` del repositorio ya no trunca a 256 tokens; las herramientas que lo leen directamente deben fijar su propio limite.
- Riesgo de alucinacion no aplica directamente al ser un modelo de representaciones, pero la calidad de recuperacion depende del dominio de entrenamiento (QA, FAQ y web japonesas).
- Licencia Apache 2.0 permite uso comercial; no se declaran restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- SAE de origen: https://huggingface.co/tkhshtsh0917/ruri-v3-pt-310m-sae-65k
- Modelo hermano (dimensiones de vocabulario): https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- Repositorio muscari: https://github.com/tkhshtsh0917/muscari
- Documentacion: https://tkhshtsh0917.github.io/muscari/
- Guia de motor de busqueda: https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Paquete PyPI: https://pypi.org/project/muscari/
- Datasets: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft, https://huggingface.co/datasets/hpprc/mqa-ja, https://huggingface.co/datasets/hotchpotch/JFWIR
