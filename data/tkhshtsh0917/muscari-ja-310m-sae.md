# tkhshtsh0917/muscari-ja-310m-sae

## Resumen

muscari-ja-310m-sae es un recuperador disperso (sparse retriever) para japones construido sobre el encoder denso cl-nagoya/ruri-v3-pt-310m (315M parametros). Lo desarrolla tkhshtsh0917 como modelo de referencia del toolkit muscari, y su caracteristica distintiva es que las dimensiones del vector disperso no son tokens del vocabulario, sino los 65.536 latentes de un autoencoder disperso (SAE) entrenado sobre las activaciones del encoder; 27 de esos latentes quedan excluidos por activarse en mas de la mitad de los documentos de entrenamiento.

El modelo transforma consultas y documentos en vectores dispersos aptos para un indice invertido (impact index), con similitud por producto escalar. Resuelve el problema de la recuperacion lexica en japones sin depender de coincidencia exacta de terminos: al proyectar sobre latentes del SAE, captura relaciones semanticas que un SPLADE clasico sobre vocabulario no alcanza, manteniendo la eficiencia de un motor de busqueda tradicional.

Es relevante porque iguala a un modelo denso del mismo tamano en las tareas de retrieval y reranking de JMTEB-lite (nDCG@10 medio de 0,785 frente a 0,776 de ruri-v3-310m a 8.192 tokens), permite recortar los vectores a los 64 pesos mayores por consulta y 256 por documento con una perdida de nDCG@10 de como maximo 0,005, y ofrece latencias de busqueda de 2,4 ms por consulta sobre un indice Lucene en un solo hilo de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder de cl-nagoya/ruri-v3-pt-310m) con cabeza de pooling SAE de 65.536 latentes |
| Parametros totales | 314.611.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por defecto; configurable hasta 8.192 via `model.max_seq_length`; entrenado a 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte del encoder denso ruri-v3-pt-310m de cl-nagoya, basado en ModernBERT, y le superpone una cabeza de pooling que proyecta las representaciones sobre los 65.536 latentes de un autoencoder disperso preentrenado (tkhshtsh0917/ruri-v3-pt-310m-sae-65k). El encoder del SAE se almacena dentro del propio modelo en `1_SAEPooling/model.safetensors` y permanece congelado durante el ajuste fino, de modo que la carga no requiere descargar el repositorio del SAE por separado. La similitud se calcula por producto escalar y los prompts registrados son `検索クエリ: ` (query) y `検索文書: ` (document), heredados de los modelos ruri-v3.

El entrenamiento consistio en una unica ejecucion sobre 330.078 filas de preguntas y respuestas en japones, FAQ web y paginas web, ampliadas a 352.000 filas con un positivo y cuatro negativos muestreados aleatoriamente por fuente con semilla 42 (4 partes de Wikipedia QA, 3 de FAQ web y 3 de paginas web, segun la composicion truncada en la model card). Se usaron los datasets cl-nagoya/ruri-v3-dataset-ft, hpprc/mqa-ja y hotchpotch/JFWIR. El modelo se entreno con el toolkit muscari en el commit 5e960b8 (entre las versiones 0.1.2 y 0.1.3). Existe un hermano, muscari-ja-310m-vocab, entrenado sobre las mismas filas con la misma perdida, pasos y tasa de aprendizaje, pero con dimensiones basadas en vocabulario, lo que permite comparar ambos tipos de cabeza.

## Capacidades

- Generacion de representaciones dispersas para recuperacion de informacion (retrieval) en japones, tanto para consultas como para documentos.
- Busqueda en indice invertido con impacto (impact index), apta para motores como Lucene.
- Recorte de vectores en tiempo de busqueda a los N pesos mayores (`max_active_dims`), con perdida minima de calidad.
- Manejo de entradas largas: aunque se entrena a 256 tokens, lee hasta 8.192, lo que mejora el rendimiento en documentos largos (MLDR: 0,562 frente a 0,440 de ruri-v3-310m).
- Soporte de reranking ademas de retrieval, segun los resultados agregados de JMTEB-lite.
- Carga sin `trust_remote_code` mediante `load_model` de muscari; compatible con Sentence Transformers.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Motor de busqueda documental en japones: indexar los vectores dispersos en un indice de impacto (por ejemplo, Lucene) y servir consultas con latencias de pocos milisegundos por hilo de CPU, adecuado para corpus de cientos de miles de documentos.
- Busqueda semantica en FAQ y atencion al cliente: el modelo se entreno con FAQ web y puede emparejar preguntas de usuarios con respuestas canonicas aunque no compartan terminos exactos, gracias a la proyeccion sobre latentes del SAE.
- Recuperacion sobre documentos largos: con `model.max_seq_length` elevado a 8.192, puede indexar articulos, informes o paginas extensas donde un recuperador limitado a 512 tokens perderia contexto (ventaja demostrada en MLDR).
- Primera etapa de un pipeline RAG: generar vectores dispersos para el recall inicial y combinarlos con un reranker denso o cross-encoder en la segunda etapa, aprovechando su bajo coste de almacenamiento tras el recorte a 64/256 pesos.
- Busqueda en corpus academicos o periodisticos japoneses: su rendimiento en las tareas de NLP Journal a 8.192 tokens lo hace util para indexar publicaciones tecnicas y prensa.
- Despliegue en infraestructura sin GPU: la codificacion de consultas tarda entre 118 y 302 ms en CPU, viable para servicios de baja concurrencia o entornos edge, mientras que la codificacion en GPU (RTX 4090) baja a unos 18 ms.
- Experimentacion en recuperacion dispersa: al ser el modelo de referencia del toolkit muscari y tener un gemelo con cabeza de vocabulario, sirve para comparar estrategias de dimensiones (SAE frente a vocabulario) en investigacion.

## Benchmarks y rendimiento

| Benchmark / metrica | muscari-ja-310m-sae | Referencia |
|---|---|---|
| JMTEB-lite retrieval + reranking, nDCG@10 medio (16 tareas, 8.192 tokens) | 0,785 | 0,776 (ruri-v3-310m denso a 8.192) |
| JMTEB-lite, nDCG@10 medio (512 tokens, por defecto) | 0,760 | no disponible |
| MLDR | 0,562 | 0,440 (ruri-v3-310m) |
| Perdida de nDCG@10 al recortar a 64/256 pesos | como maximo 0,005 | no aplica |
| Latencia de busqueda (MIRACL Lite, 105.064 docs, Lucene, 1 hilo CPU) | 2,4 ms/consulta (2,0 ms con vectores recortados) | 1,9 ms (japanese-splade-v2) |
| Codificacion de consulta en RTX 4090 | ~18 ms | no disponible |
| Codificacion de consulta en CPU | 118-302 ms | no disponible |

Los resultados corresponden a una unica ejecucion por modelo segun la model card. El modelo es mas debil que ruri-v3-310m en JaGovFaqs y Mintaka, y que japanese-splade-v2 en Mr. TyDi y MIRACL.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,7 GB para los 315M parametros, mas el overhead de activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: RTX 4090 para codificacion de baja latencia (~18 ms por consulta); A100 o H100 para lotes grandes de indexacion; tambien funciona en GPUs modestas (RTX 3060, T4).
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas; tambien es viable en CPU para consultas individuales (118-302 ms).
- Opciones de despliegue: sentence-transformers con el paquete muscari (`load_model`), Text Embeddings Inference (tag `text-embeddings-inference`), y exportacion de vectores a un motor de busqueda con indice de impacto como Lucene (guia oficial de muscari).
- Latencia y throughput: busqueda de 2,4 ms por consulta (2,0 ms con vectores recortados) en un hilo de CPU sobre MIRACL Lite; codificacion de consulta de ~18 ms en RTX 4090. Throughput de indexacion no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | JMTEB-lite nDCG@10 | Licencia |
|---|---|---|---|---|---|
| muscari-ja-310m-sae | 315M | 512 por defecto, hasta 8.192 | Disperso (SAE) | 0,785 (8.192 tok) | Apache 2.0 |
| cl-nagoya/ruri-v3-310m | ~315M | no disponible | Denso | 0,776 (8.192 tok) | no disponible |
| japanese-splade-v2 | no disponible | no disponible | Disperso (vocabulario) | no disponible (mejor en Mr. TyDi y MIRACL) | no disponible |
| muscari-ja-310m-vocab | 315M (base) | hasta 8.192 | Disperso (vocabulario) | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- Solo soporta japones; no se ha entrenado ni evaluado en otros idiomas.
- Es un modelo de representaciones, no generativo: no responde preguntas ni genera texto por si mismo.
- Rendimiento inferior al denso ruri-v3-310m en JaGovFaqs y Mintaka, y a japanese-splade-v2 en Mr. TyDi y MIRACL; conviene evaluar por dominio antes de adoptarlo.
- Los resultados de JMTEB-lite provienen de una unica ejecucion por modelo, sin intervalos de confianza; la variabilidad entre ejecuciones no se ha caracterizado.
- Requiere el paquete muscari (version 0.2.1 recomendada) para cargarse sin `trust_remote_code`; con muscari 0.1.x hay que usar la revision `muscari-0.1`. Sin muscari, Sentence Transformers rechaza la carpeta.
- El `tokenizer.json` del repositorio ya no trunca a 256 tokens; las herramientas que lo lean directamente veran textos completos y deben aplicar su propio limite.
- Riesgo de sesgo y alucinacion no evaluado en la model card; al ser un recuperador, el riesgo principal es recuperar documentos irrelevantes o sesgados del corpus indexado.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni evaluaciones de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Modelo gemelo con cabeza de vocabulario: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- Autoencoder disperso base: https://huggingface.co/tkhshtsh0917/ruri-v3-pt-310m-sae-65k
- Encoder base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Repositorio del toolkit muscari: https://github.com/tkhshtsh0917/muscari
- Release v0.2.1: https://github.com/tkhshtsh0917/muscari/releases/tag/v0.2.1
- Documentacion: https://tkhshtsh0917.github.io/muscari/
- Guia de busqueda con motor: https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Dataset de ajuste: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Dataset mqa-ja: https://huggingface.co/datasets/hpprc/mqa-ja
- Dataset JFWIR: https://huggingface.co/datasets/hotchpotch/JFWIR
