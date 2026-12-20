# tkhshtsh0917/muscari-ja-310m-sae

## Resumen

muscari-ja-310m-sae es un recuperador disperso (sparse retriever) para japones desarrollado por tkhshtsh0917 y publicado bajo licencia Apache 2.0. Se construye sobre el encoder ModernBERT cl-nagoya/ruri-v3-pt-310m (315M de parametros) y transforma consultas y documentos en vectores dispersos cuyas dimensiones son los 65.536 latentes de un autoencoder disperso (SAE) entrenado sobre el propio encoder, de los cuales se excluyen 27 por estar activos en mas de la mitad de los documentos de entrenamiento. El resultado es un modelo de recuperacion aprendida de tipo SPLADE que puede indexarse en un indice invertido clasico.

Su relevancia reside en que iguala el rendimiento de recuperacion y reranking de un modelo denso del mismo tamano (nDCG@10 medio de 0,785 frente a 0,776 de cl-nagoya/ruri-v3-310m a 8.192 tokens en JMTEB-lite), pero con vectores dispersos que permiten busqueda por impacto en Lucene a 2,4 ms por consulta en un solo hilo de CPU, y con recorte de vectores (64 pesos por consulta, 256 por documento) que reduce el nDCG@10 como maximo 0,005. Ademas, el modelo se carga sin `trust_remote_code` mediante la libreria muscari y soporta entradas de hasta 8.192 tokens, lo que mejora notablemente el rendimiento en documentos largos (0,562 frente a 0,440 en MLDR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza de proyeccion dispersa sobre los latentes de un SAE (65.536 dimensiones, 27 excluidas) |
| Parametros totales | 314.611.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por defecto; configurable hasta 8.192 (`model.max_seq_length`); entrenado a 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte del encoder cl-nagoya/ruri-v3-pt-310m (ModernBERT de 315M de parametros) y le anade una cabeza de recuperacion dispersa cuyas dimensiones corresponden a los 65.536 latentes de un autoencoder disperso entrenado sobre el encoder, tkhshtsh0917/ruri-v3-pt-310m-sae-65k. El encoder del SAE se almacena dentro del propio modelo en `1_SAEPooling/model.safetensors` y permanece congelado durante el entrenamiento de la cabeza. La similitud se calcula por producto escalar y los prompts registrados son `検索クエリ: ` (consulta) y `検索文書: ` (documento), los mismos que usan los modelos ruri-v3.

El entrenamiento se realizo con el toolkit muscari (commit 5e960b8, entre las versiones 0.1.2 y 0.1.3) sobre 330.078 filas de preguntas y respuestas en japones, FAQ web y paginas web, con el SAE congelado. Los conjuntos de datos declarados son cl-nagoya/ruri-v3-dataset-ft, hpprc/mqa-ja y hotchpotch/JFWIR. Existe un hermano con dimensiones de vocabulario (tkhshtsh0917/muscari-ja-310m-vocab) entrenado sobre las mismas filas, con la misma funcion de perdida, pasos y tasa de aprendizaje, para poder comparar ambos tipos de cabeza.

## Capacidades

- Recuperacion de informacion dispersa (learned sparse retrieval) en japones: convierte consultas y documentos en vectores dispersos indexables en un indice invertido.
- Similitud por producto escalar entre vectores de consulta y de documento.
- Soporte de prompts diferenciados para consulta y documento (registrados como `query` y `document`).
- Recorte de vectores en tiempo de busqueda (`max_active_dims`), por ejemplo 64 pesos por consulta y 256 por documento.
- Manejo de entradas largas hasta 8.192 tokens, con buen rendimiento en documentos extensos.
- Integracion con Sentence Transformers y con la libreria muscari; carga sin `trust_remote_code` usando `muscari.evaluation.models.load_model`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Combinacion de puntuaciones con el modelo multi-vector tkhshtsh0917/astilbe-ja-310m.
- No es un modelo generativo: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda empresarial en japones: indexar documentos internos como vectores dispersos en Lucene y recuperar con baja latencia (2,4 ms por consulta en un hilo de CPU), aprovechando el recorte de vectores para reducir el coste de almacenamiento.
- Motores de busqueda web o corporativa: sustituir o complementar un recuperador denso con un indice de impacto, manteniendo calidad comparable (nDCG@10 medio de 0,785 en JMTEB-lite) con infraestructura de busqueda clasica.
- Reranking de resultados: usar las puntuaciones del modelo para reordenar candidatos recuperados por un primer estadio, ya que el modelo rinde a nivel de modelo denso en tareas de reranking.
- Recuperacion sobre documentos largos: articulos, informes o normativas de hasta 8.192 tokens, donde el modelo supera al denso ruri-v3-310m en MLDR (0,562 frente a 0,440).
- Preguntas y respuestas sobre FAQ web: el entrenamiento incluye FAQ web y paginas web en japones, lo que lo hace adecuado para asistentes de soporte que recuperan respuestas de una base de conocimiento.
- Busqueda hibrida con recuperacion multi-vector: combinar la puntuacion de este modelo con la de astilbe-ja-310m para mejorar el ranking final.
- Despliegue en CPU: escenarios con recursos limitados donde no hay GPU, ya que la codificacion de consultas tarda entre 118 y 302 ms en CPU y la busqueda es de milisegundos.

## Benchmarks y rendimiento

| Metrica | muscari-ja-310m-sae | cl-nagoya/ruri-v3-310m (denso) | japanese-splade-v2 |
|---|---|---|---|
| nDCG@10 medio JMTEB-lite (16 tareas, 8.192 tokens) | 0,785 | 0,776 | no disponible |
| nDCG@10 medio JMTEB-lite (512 tokens, por defecto) | 0,760 | no disponible | no disponible |
| MLDR (documentos largos) | 0,562 | 0,440 | no disponible |
| Latencia de busqueda (MIRACL Lite, 105.064 docs, 100 mejores, 1 hilo CPU) | 2,4 ms (2,0 ms con vectores recortados) | no disponible | 1,9 ms |
| Codificacion de consulta | ~18 ms en RTX 4090; 118-302 ms en CPU | no disponible | no disponible |
| Perdida por recorte de vectores (64 pesos consulta / 256 documento) | como maximo 0,005 de nDCG@10 | no disponible | no disponible |

Los datos corresponden a una unica ejecucion por modelo segun la model card. El modelo es mas debil que el denso ruri-v3-310m en JaGovFaqs y Mintaka, y que japanese-splade-v2 en Mr. TyDi y MIRACL.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 314,6M de parametros en precision completa (fp32) serian aproximadamente 1,3 GB de pesos, y en fp16/bf16 alrededor de 0,7 GB, mas el coste de activaciones segun la longitud de entrada.
- GPU recomendadas: la model card cita una RTX 4090 para la codificacion de consultas (~18 ms); no se especifican otras GPU.
- Cabe en GPU de consumo: si, dado el tamano del modelo (315M de parametros), es apto para GPU de consumo con suficiente VRAM para el modelo y las activaciones.
- Opciones de despliegue: Sentence Transformers con la libreria muscari (`load_model` o `SparseEncoder`), text-embeddings-inference, endpoints compatibles; para la busqueda, indice de impacto en Lucene segun la guia de muscari.
- Latencia y throughput: codificacion de consulta ~18 ms en RTX 4090 y 118-302 ms en CPU; busqueda de 2,4 ms por consulta en un hilo de CPU sobre 105.064 documentos (MIRACL Lite).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| muscari-ja-310m-sae | Disperso (SAE, 65.536 dims) | 315M | 512 por defecto, hasta 8.192 | nDCG@10 0,785 en JMTEB-lite a 8.192; MLDR 0,562 | Apache 2.0 |
| cl-nagoya/ruri-v3-310m | Denso | ~315M | no disponible | nDCG@10 0,776 en JMTEB-lite a 8.192; MLDR 0,440 | no disponible |
| japanese-splade-v2 | Disperso (vocabulario) | no disponible | no disponible | Mejor en Mr. TyDi y MIRACL; busqueda 1,9 ms | no disponible |
| muscari-ja-310m-vocab | Disperso (vocabulario) | 315M (mismo encoder) | igual que el modelo | Entrenado con la misma configuracion que este modelo | Apache 2.0 |

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues declaradas.
- Es un modelo de recuperacion, no generativo: no produce texto ni responde preguntas directamente.
- Mas debil que el denso ruri-v3-310m en JaGovFaqs y Mintaka, y que japanese-splade-v2 en Mr. TyDi y MIRACL.
- Los resultados de benchmarks provienen de una unica ejecucion por modelo, por lo que la variabilidad no esta caracterizada.
- Requiere la libreria muscari para cargarse sin `trust_remote_code`; sin ella, Sentence Transformers rechaza la carpeta. Con muscari 0.1.x hay que cargar la revision etiquetada `muscari-0.1`.
- El `tokenizer.json` del repositorio ya no trunca a 256 tokens; las herramientas que lo lean directamente deben fijar su propio limite.
- El encoder del SAE esta congelado y almacenado en el modelo, lo que incrementa el tamano del repositorio (1,5 GB).
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- Riesgo de alucinacion no aplica directamente al ser un recuperador, pero la calidad de la recuperacion depende de la cobertura del indice y del dominio de entrenamiento (QA, FAQ web y paginas web en japones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Encoder base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- SAE utilizado: https://huggingface.co/tkhshtsh0917/ruri-v3-pt-310m-sae-65k
- Hermano con dimensiones de vocabulario: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- Modelo multi-vector combinable: https://huggingface.co/tkhshtsh0917/astilbe-ja-310m
- Repositorio del toolkit muscari: https://github.com/tkhshtsh0917/muscari
- Documentacion de muscari: https://tkhshtsh0917.github.io/muscari/
- Guia de busqueda con motor: https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Paquete en PyPI: https://pypi.org/project/muscari/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Datasets: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft, https://huggingface.co/datasets/hpprc/mqa-ja, https://huggingface.co/datasets/hotchpotch/JFWIR
