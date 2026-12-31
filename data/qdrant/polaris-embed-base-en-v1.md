# Qdrant/polaris-embed-base-en-v1

## Resumen

Polaris (identificador `Qdrant/polaris-embed-base-en-v1`) es un modelo de embeddings de texto en ingles desarrollado por Qdrant, pensado para busqueda semantica y RAG. Deriva del modelo base `Alibaba-NLP/gte-modernbert-base` y comparte su arquitectura ModernBERT, con 149 millones de parametros, una ventana de contexto de hasta 8.192 tokens y vectores de salida de 768 dimensiones normalizados para similitud coseno. Se publica bajo licencia Apache 2.0.

El modelo codifica consultas y documentos con el mismo encoder y no necesita prefijos de tarea, lo que simplifica los pipelines de recuperacion. Qdrant publica variantes optimizadas (INT8 y 4-bit TurboQuant para el motor Qdrant) y soporte de despliegue via sentence-transformers, FastEmbed (ONNX) y TEI. En la comparativa del autor obtiene 56,0 de nDCG@10 medio en BEIR (15 datasets), 66,4 en MTEB English v2 y 59,8 enRTEB English, compitiendo en su franja de 149M parametros con `bge-base-en-v1.5`, `nomic-embed-text-v1.5` y `granite-embedding-english-r2`.

Es relevante ahora por su combinacion de contexto largo (8.192 tokens) con un encoder eficiente de 149M parametros, lo que reduce costes de indexacion frente a modelos de mayor tamano como `embeddinggemma-300m`, a costa de un score ligeramente inferior en algunos agregados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base_model Alibaba-NLP/gte-modernbert-base) |
| Parametros totales | 149.014.272 (149M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32, INT8 (modelo `-Q`), 4-bit TurboQuant (integración Qdrant) |
| Dimension de salida | 768 dimensiones (coseno, normalizado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Pipeline | sentence-similarity |
| Librerias | sentence-transformers (>=6.0.0), FastEmbed (>=0.10.1), text-embeddings-inference |
| Tamano del repo | 2,0 GB |

## Arquitectura y entrenamiento

Polaris se construye sobre ModernBERT (vía el checkpoint `Alibaba-NLP/gte-modernbert-base`), un encoder bidireccional con soporte nativo de contextos largos. Codifica consultas y documentos sin prefijos de tarea y emite vectores de 768 dimensiones normalizados. El checkpoint de referencia contiene 149.014.272 parametros a precision completa.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF/DPO o contrastive learning con datos propietarios. Lo que si se documenta es la evaluacion exhaustiva sobre BEIR, MTEB English v1/v2, RTEB English, LEMB y CoIR, ademas de una comparativa con modelos similares de la misma familia de tamano. Los pesos se distribuyen en safetensors (FP32) y ONNX (para FastEmbed/TEI), con una variante INT8 (`-Q`) de 248 MB que conserva el 98,9% del score FP32 de recuperacion, y una codificacion 4-bit TurboQuant integrada en Qdrant que ocupa 1/8 del espacio y mantiene el 100% del nDCG@10 medido a 768 dimensiones.

## Capacidades

- Generacion de embeddings de texto en ingles para similitud semantica, recuperacion y clustering.
- Codificacion uniforme de consultas y documentos sin prefijos de tarea.
- Ventana de contexto de 8.192 tokens, apta para documentos largos y pasajes de RAG.
- Vectores de 768 dimensiones normalizados, compatibles con similitud coseno.
- Integracion con Qdrant (busqueda vectorial y cuantizacion TurboQuant 4-bit).
- Compatible con FastEmbed (ONNX), sentence-transformers, TEI y ejecucion GPU/CoreML.
- Soporte multilingue: solo ingles.
- No es un modelo generativo: no realiza tool calling, agentes ni razonamiento de multiples pasos.

## Casos de uso

- Busqueda semantica en corpus tecnicos largos: con 8.192 tokens de contexto se pueden indexar documentos extensos sin troceado agresivo, reduciendo la perdida de senal semantica.
- RAG sobre documentacion empresarial: encaja como encoder de recuperacion densa en pipelines Retrieval-Augmented Generation; la codificacion uniforme de consulta y documento simplifica el pipeline.
- Recuperacion de codigo: el resultado de 71,7 en CoIR (10 tareas) y 72,0 en MTEB Code v1 lo hace util en buscadores de codigo o asistentes de desarrollo.
- Clasificacion y moderacion de contenido: los embeddings de 768 dimensiones sirven como representaciones para clasificadores aguas abajo (classification 80,8 en MTEB v2).
- Deduplicacion y clustering de documentos: la capacidad de clustering (46,9) y la dimension reducida facilitan agrupar articulos, tickets o feedback.
- Busqueda en dominios especializados (legal, financiacion, sanidad): las tareas RTEB English (59,8) cubren esos ambitos.
- Despliegue en periferico con INT8: el modelo `-Q` de 248 MB corre en CPU o portatiles con FastEmbed, util para busqueda local sin GPU.
- Reranking en pipelines de dos etapas: los scores de reranking (47,7) permiten usarlo como segunda fase sobre un recuperador mas rapido.

## Benchmarks y rendimiento

Resultados publicados por el autor (escala 0-100; Polaris evaluado a 8.192 tokens):

| Modelo | Parametros | BEIR (15) | MTEB EN v2 (41) | RTEB EN (14) | LEMB largo (6) | CoIR codigo (10) |
|---|---:|---:|---:|---:|---:|---:|
| **Polaris** | 149M | **56,0** | 66,4 | 59,8 | 59,9 | **71,7** |
| gte-modernbert-base | 149M | 55,2 | no disponible | no disponible | no disponible | 71,1 |
| gte-base-en-v1.5 | 137M | 54,1 | no disponible | 49,0 | no disponible | no disponible |
| bge-base-en-v1.5 | 110M | 53,3 | 65,1 | 48,7 | 33,9 | no disponible |
| granite-embedding-english-r2 | 149M | 53,1 | 62,8 | 53,1 | **65,6** | 54,7 |
| nomic-embed-text-v1.5 | 137M | 51,8 | 62,2 | no disponible | 30,6 | no disponible |
| embeddinggemma-300m | 308M | 54,3 | **69,7** | **64,6** | 55,3 | 67,3 |

MTEB English v1 (56 tareas): Polaris 64,5; gte-modernbert-base 64,4; gte-base-en-v1.5 64,1; bge-base-en-v1.5 63,2; nomic-embed-text-v1.5 61,1; granite-embedding-english-r2 60,0.

MTEB Code v1 (12 tareas): Polaris 72,0; embeddinggemma-300m 68,8; granite-embedding-english-r2 57,2.

BEIR por dataset (nDCG@10), Polaris vs gte-modernbert-base:

| Dataset | Polaris | gte-modernbert-base |
|---|---:|---:|
| ArguAna | 74,2 | 74,6 |
| ClimateFEVER | 45,7 | 45,9 |
| CQADupStack | 44,5 | 42,6 |
| DBPedia | 41,9 | 41,4 |
| FEVER | 93,7 | 94,0 |
| FiQA | 52,6 | 49,5 |
| HotpotQA | 71,7 | 70,4 |
| MS MARCO | 41,8 | 39,9 |
| NFCorpus | 36,0 | 34,3 |
| NQ | 57,6 | 56,1 |
| Quora | 88,9 | 88,6 |
| SCIDOCS | 21,2 | 20,4 |
| SciFact | 77,1 | 76,4 |
| Touché-2020 | 21,6 | 18,0 |
| TREC-COVID | 72,0 | 75,8 |
| **Media** | **56,0** | 55,2 |

## Requisitos de hardware

- Inferencia FP32: el repo pesa 2,0 GB; requiere del orden de 2 GB de VRAM/RAM para el modelo en si. Apto para GPUs consumer con 4-6 GB o superiores; en Mac via CoreML el cache de FastEmbed ocupa aproximadamente 3,3 GB la primera vez.
- Variante INT8 (`-Q`): 248 MB; ejecutable en CPU de portatil o instancias CPU pequenas con FastEmbed, sin GPU.
- Variante 4-bit TurboQuant: para el motor Qdrant, reduce el espacio de codigos a 1/8 sin perdida medida de nDCG@10.
- GPUs recomendadas: cualquiera con >=4 GB para FP32; A100/H100 no son necesarias dado el tamano del encoder. GPU consumer como RTX 3060/4090 sobran para inferencia y, en su caso, indexacion masiva.
- OPCIONES de despliegue: sentence-transformers, FastEmbed (ONNX, con onnxruntime-gpu si hay GPU), text-embeddings-inference (TEI), y el servicio propio de Qdrant para busqueda vectorial.
- Latencia y throughput: la model card incluye una seccion titulada "Inference speed" pero no se proporcionan cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR | MTEB EN v2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| **Polaris** | 149M | 8.192 | **56,0** | 66,4 | Apache 2.0 | Hugging Face, FastEmbed, TEI |
| bge-base-en-v1.5 | 110M | no disponible | 53,3 | 65,1 | MIT (upstream) | HF, muy extendido |
| nomic-embed-text-v1.5 | 137M | no disponible | 51,8 | 62,2 | Apache 2.0 | HF, muy extendido |
| embeddinggemma-300m | 308M | no disponible | 54,3 | **69,7** | Gemma (uso comercial con condiciones) | HF |
| granite-embedding-english-r2 | 149M | no disponible | 53,1 | 62,8 | Apache 2.0 | HF (IBM) |

Nota: la columna "Contexto" de los modelos comparables no aparece en la informacion disponible; solo Polaris documenta 8.192 tokens explicitamente.

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado ni evaluado para otros idiomas.
- Es un encoder de embeddings, no un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica en sentido estricto, pero la recuperacion puede fallar en dominios muy alejados de los datasets evaluados; los scores en SCIDOCS (21,2) y Touché-2020 (21,6) son bajos, lo que indica debilidad en ese tipo de retrieval.
- Requiere `fastembed>=0.10.1` o `sentence-transformers>=6.0.0`; versiones anteriores no cargarán el modelo correctamente.
- La cuantizacion INT8 conserva aproximadamente el 98,9% del score FP32; para aplicaciones sensibles conviene validar el impacto en tu dominio.
- El modelo fue publicado el 21 de diciembre de 2026 (actualizado el 30 de diciembre de 2026) con solo 385 descargas y 1 like; el ecosistema y la documentacion de terceros son escasos, por lo que conviene probar antes de adoptarlo en produccion.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, siempre que se mantenga el aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Qdrant/polaris-embed-base-en-v1
- Qdrant (motor de busqueda vectorial): https://qdrant.tech/
- Repositorio de Qdrant en GitHub: https://github.com/qdrant/qdrant
- Documentacion de Qdrant: https://qdrant.tech/documentation/
- Releases de Qdrant: https://github.com/qdrant/qdrant/releases
- Qdrant Cloud: https://cloud.qdrant.io/
- Repositorio de resultados MTEB: https://github.com/embeddings-benchmark/results
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
