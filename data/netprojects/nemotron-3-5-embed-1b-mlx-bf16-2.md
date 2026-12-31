# netprojects/Nemotron-3.5-Embed-1B-MLX-bf16

## Resumen

Nemotron-3.5-Embed-1B-MLX-bf16 es la conversion a formato MLX del modelo de embeddings de NVIDIA Nemotron-3.5-Embed-1B-BF16, realizada por NetProjects para su ejecucion en Apple Silicon. Se trata de un modelo de recuperacion de informacion (retrieval) que proyecta consultas textuales y documentos, ya sean texto o imagenes de pagina, en un mismo espacio vectorial, lo que permite busqueda semantica multimodal. No es un modelo de generacion: su proposito es extraer representaciones vectoriales normalizadas en L2 para similitud coseno.

El modelo esta construido sobre la arquitectura mistral3 y cuenta con 1.554.710.528 parametros en bf16, con una ventana de contexto de hasta 32.768 tokens y un unico idioma soportado declarado, el ingles. Su interes practico radica en que preserva el comportamiento numerico del modelo original de NVIDIA (coseno minimo de 0,9999 frente a la implementacion de referencia en float32) mientras reduce el peso a 3,0 GB y habilita inferencia local en portatiles Apple con GPU integrada y VRAM unificada.

Al ser un build de formato y no un modelo nuevo, los creditos del modelo corresponden a NVIDIA bajo licencia OpenMDW 1.1, y el repositorio de NetProjects solo cambia el formato de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral3 (modelo multimodal con torre de lenguaje y vision encoder + projector) |
| Parametros totales | 1.554.710.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 (torre de lenguaje, vision encoder, projector y normas en bf16; mean pooling y normalizacion L2 en float32). Sin otras cuantizaciones publicadas para este repositorio |
| Idiomas soportados | ingles (en) |
| Licencia | OpenMDW License Agreement 1.1 (licencia de NVIDIA; el modelo base se apoya en mistralai/Ministral-3-3B-Instruct-2512-BF16 bajo Apache-2.0) |
| Formato de pesos | safetensors, libreria mlx |

## Arquitectura y entrenamiento

La arquitectura subyacente es mistral3, disenada para procesar tanto texto como imagenes: un vision encoder y un projector convierten imagenes de pagina en embeddings alineados con los del texto, y la torre de lenguaje produce las representaciones finales. La agregacion se realiza mediante mean pooling y la salida se normaliza en L2 (calculada en float32). El modelo admite pooling Matryoshka, de modo que pueden generarse vectores de menor dimension (por ejemplo, 512 o 1024) con perdida controlada de calidad. Las entradas siguen el chat template de NVIDIA con los prefijos `query: …` para consultas y `passage: …` para documentos, y aceptan una imagen por documento.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO. Al tratar de un modelo de embeddings, lo relevante es que su entrenamiento es de tipo contrastivo para recuperacion, pero los detalles no estan disponibles. La innovacion del repositorio es estrictamente de inferencia: el port a MLX permite ejecutar el modelo en Apple Silicon con resultados equivalentes al original, y la tokenizacion es identica a la del modelo de NVIDIA en todas las entradas probadas.

## Capacidades

- Generacion de embeddings para recuperacion de informacion, con similitud coseno y vectores normalizados en L2.
- Busqueda multimodal: consultas en texto frente a documentos de texto o imagenes de pagina (por ejemplo, paginas escaneadas de articulos, informes o libros).
- Recuperacion de documentos largos, con soporte de entradas de mas de 4.000 tokens y hasta 32.768.
- Matryoshka embedding y truncado de dimensiones (512, 1024, etc.) para ajustar coste de almacenamiento y latencia.
- Reranking y servidor HTTP local con endpoints al estilo OpenAI `/v1/embeddings` y Cohere/Jina `/v1/rerank`, con imagenes en data URL o base64.
- No dispone de tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de extraccion de caracteristicas.
- Idiomas: solo ingles.

## Casos de uso

- Busqueda semantica sobre documentacion tecnica en ingles: se indexan articulos y manuales como vectores de 1024 o 512 dimensiones y se recuperan por similitud coseno, aprovechando el contexto de 32.768 tokens para secciones extensas.
- Recuperacion documental con paginas escaneadas (RAG sobre PDFs): el modelo coloca imagenes de pagina en el mismo espacio que las consultas textuales, lo que evita depender de un OCR previo para localizar informacion.
- Reranking local en un pipeline de busqueda hifrida: el servidor incluido expone `/v1/rerank` al estilo Cohere/Jina y permite reordenar candidatos en Apple Silicon sin infraestructura GPU externa.
- Asistentes de soporte interno sobre bases de conocimiento: se generan embeddings de tickets y articulos para sugerir respuestas, con compresion a 512 dimensiones para reducir el indice en memoria.
- Evaluacion academica y reproducibilidad: el modelo sirve para comparar resultados MTEB/BEIR en portatiles Mac, dado que reproduce el comportamiento del modelo de NVIDIA con coseno superior a 0,9999.
- Prototipado de aplicaciones de busqueda en entornos sin GPU NVIDIA: al ejecutarse en Apple Silicon, permite desarrollar y medir calidad de recuperacion antes de migrar a un servidor con `transformers` o `vLLM`.
- Deduplicacion y clustering de documentos en ingles: la normalizacion L2 y la salida en un espacio comun simplifican el agrupamiento y la deteccion de contenido repetido.

## Benchmarks y rendimiento

Resultados medidos sobre este build (referencia: codigo de NVIDIA en transformers, ejecutado en float32):

| Prueba | Entradas | Coseno a NVIDIA (min / media) | Mismo top-1 | Solapamiento top-10 |
|---|---|---|---|---|
| Consultas y abstracts de SciFact | 200 | 0,9999 / 1,0000 | 40/40 | 1,00 |
| Documentos largos (4K+ tokens) e imagenes de pagina | 52 (3 largos, 8 imagenes) | 0,9999 / 1,0000 | 10/10 | 1,00 |

El coseno minimo en imagenes de pagina y en documentos de 4K+ tokens es tambien 0,9999. La tokenizacion es identica a la original en todas las entradas.

Recuperacion de imagenes de pagina (ViDoRe v3 Computer Science, ingles; 1.360 imagenes de pagina; nDCG@10 calculado segun MTEB, revision `fb7fb69`):

| Variante | nDCG@10 | Recall@100 |
|---|---|---|
| Este build (1024-d) | 0,7645 | 0,9717 |
| Puntuacion publicada de NVIDIA (MTEB, modelo original) | 0,7642 | no disponible |
| Este build, Matryoshka 1024-d | 0,7561 | no disponible |
| Este build, Matryoshka 512-d | 0,7286 | no disponible |

Recuperacion de texto (SciFact, BEIR, conjunto de test completo: 300 consultas y 5.183 abstracts): nDCG@10 de 0,7501 y Recall@100 de 0,96.

Velocidad (solo texto; servidores parados; memoria pico):

| Tokens por entrada | Batch | Docs/s | Tokens/s | Memoria pico |
|---|---|---|---|---|
| 506 | 1 | 46,7 | 23.629 | 2,64 GB |
| 506 | 16 | 59,2 | 29.956 | 3,16 GB |
| 506 | 64 | 56,25 | 28.462 | 4,47 GB |
| 4090 | 1 | 3,94 | 16.124 | 2,95 GB |
| 4090 | 16 | 3,99 | 16.307 | 6,7 GB |
| 4090 | 64 | 3,93 | 16.087 | 19,97 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,64 GB de pico con batch 1, 3,16 GB con batch 16 y 4,47 GB con batch 64 para entradas de 506 tokens; hasta 19,97 GB de pico con batch 64 y entradas de 4.090 tokens.
- GPU recomendadas: Apple Silicon con memoria unificada; el build se construyo y probo en un Apple M5 Max de 128 GB. Para batch grande conviene al menos 16 GB de memoria unificada.
- Cabe en GPU de consumo: si, en cualquier Mac con GPU integrada y suficiente memoria unificada (los modelos de esta clase no se ejecutan en GPU NVIDIA con la libreria MLX).
- Opciones de despliegue: MLX con el paquete `nemotron-retrieval-mlx` (endpoints `/v1/embeddings` y `/v1/rerank`), y, para el modelo original de NVIDIA, ecosistemas compatibles con transformers, como vLLM, TGI o llama.cpp si existen conversiones GGUF (no disponibles en el repositorio analizado).
- Throughput: 46,7 documentos/s con batch 1 y 59,2 docs/s con batch 16 a 506 tokens por entrada en el Apple M5 Max; 23.629 a 29.956 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Observaciones |
|---|---|---|---|---|---|
| netprojects/Nemotron-3.5-Embed-1B-MLX-bf16 | 1,55 B | 32.768 | Si (texto + imagen de pagina) | OpenMDW 1.1 | Build MLX bf16; nDCG@10 de 0,7645 en ViDoRe v3 CS (ingles) |
| nvidia/Nemotron-3.5-Embed-1B-BF16 | 1,55 B | 32.768 | Si | OpenMDW 1.1 | Modelo original; nDCG@10 de 0,7642 en ViDoRe v3 CS; requiere transformers |
| Otros modelos de embedding de ~1 B con recuperacion multimodal | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; las consultas y documentos en castellano no estan cubiertos y degradaran la recuperacion.
- No es un modelo generativo: no produce respuestas, codigo ni texto; solo vectores.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de recuperar documentos irrelevantes cuando la consulta esta fuera del dominio de entrenamiento.
- Restricciones de licencia: OpenMDW 1.1 es una licencia con condiciones especificas; no debe asumirse uso comercial sin revisar el archivo LICENSE y el NOTICE (el modelo base apoya en Ministral-3-3B bajo Apache-2.0 mientras el modelo de NVIDIA se distribuye bajo OpenMDW).
- Dependencia de Apple Silicon: el formato MLX no es ejecutable en GPU NVIDIA ni en Linux con CUDA; para despliegues en servidor conviene el original en BF16.
- Requiere respetar el chat template de NVIDIA con los prefijos `query:` y `passage:`; obviarlos produce embeddings no comparables entre si.
- Acepta una sola imagen por documento; no esta pensado para documentos de varias paginas como una sola entrada multidimensional.
- El modelo no es de NVIDIA ni esta afiliado a NVIDIA; es una conversion de terceros, por lo que la responsabilidad ante fallos de integracion recae en el usuario.
- En ViDoRe v3 CS, las dimensiones Matryoshka reducen el nDCG@10 (0,7561 a 1024-d y 0,7286 a 512-d frente a 0,7645 a dimension completa): hay que valorar esa perdida frente al ahorro de almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Embed-1B-MLX-bf16
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Codigo del proyecto (servidor y paquete de inferencia): https://github.com/internet-projects/nemotron-retrieval-mlx
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Coleccion de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Perfil de NetProjects: https://huggingface.co/netprojects
- Web de NetProjects: https://netprojects.com
- Modelo base de arquitectura (Ministral-3-3B-Instruct-2512-BF16): https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
