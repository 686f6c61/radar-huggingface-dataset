# smdesai/GLiClass-v4-Edge-CoreAI

## Resumen

GLiClass-v4-Edge-CoreAI es una conversion on-device para Apple Core AI del modelo knowledgator/gliclass-v4-edge, un clasificador zero-shot basado en DeBERTa-v3-large. Lo publica el usuario smdesai en Hugging Face y esta pensado para ejecutarse en GPU de Apple Silicon bajo iOS 27+ y macOS 27+, con pesos cuantizados a INT8.

El modelo resuelve clasificacion zero-shot y enrutado de etiquetas: dado un texto y un conjunto de etiquetas candidatas, devuelve logits calibrados para seleccionar una o varias etiquetas. Su relevancia radica en que ofrece inferencia local en dispositivo con latencias de milisegundos (8-67 ms segun longitud de contexto) y sin perdida de precision frente a FP16/FP32, lo que lo hace util para enrutado de herramientas y clasificacion en aplicaciones moviles.

La arquitectura subyacente es DeBERTa-v3-large (440M parametros, 24 capas, 16 cabezas, 1024 de dimension oculta) con una cabeza de scoring MLP y un calibrador post-hoc. El repositorio ocupa 0,5 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large (encoder transformer) + MLP scorer + calibrador post-hoc |
| Parametros totales | 440M (backbone) + 5,88M (cabeza de scoring y calibracion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2048 tokens (funciones context128, context256, context512, context1024, context2048) |
| Tipos de cuantizacion | INT8 weight-only per-block-32 simetrico con clipping en 144 capas lineales del encoder y en la tabla de embeddings de 128k palabras; cabeza de scoring en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Apple Core AI (.aimodel, main.mlirb, metadata.json) + tokenizer.json |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint knowledgator/gliclass-v4-edge (commit 885af1af8a07edf4ed34df83ca0d995ed8201283) a formato Apple Core AI. El backbone es DeBERTa-v3-large con 24 capas, 16 cabezas de atencion y 1024 de dimension oculta, al que se anaden una cabeza MLP de scoring y un calibrador post-hoc que ajusta los logits de salida. La cuantizacion es INT8 weight-only con granularidad de bloque de 32 y simetria con clipping, aplicada a las 144 capas lineales del encoder y a la tabla de embeddings de 128.000 palabras; la cabeza de scoring y calibracion (5,88M parametros) permanece en FP32 para preservar la fidelidad de la calibracion.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si se aplicaron tecnicas de RLHF o DPO. El modelo expone cinco funciones de contexto con pesos compartidos (context128 a context2048) que aceptan tensores estaticos de batch 1: input_ids, attention_mask, label_positions (hasta 64 etiquetas, con token especial <<LABEL>> de id 128001) y label_mask. Las salidas son calibrated_logits y uncalibrated_logits en float32, sobre las que se aplica sigmoid para clasificacion multi-etiqueta o softmax para etiqueta unica. El despliegue recomendado fija el modelo a GPU mediante SpecializationOptions con preferredComputeUnitKind .gpu.

## Capacidades

- Clasificacion zero-shot de texto con hasta 64 etiquetas por llamada.
- Clasificacion multi-etiqueta (via sigmoid sobre calibrated_logits) y de etiqueta unica (via softmax).
- Enrutado de herramientas (tool routing) en catalogos de hasta 60 herramientas, con nombres y descripciones o solo nombres.
- Inferencia on-device en GPU de Apple Silicon (iOS 27+, macOS 27+).
- Logits calibrados y sin calibrar para permitir umbrales ajustables.
- Funciones de contexto con pesos compartidos para distintas longitudes (128, 256, 512, 1024 y 2048 tokens).
- No dispone de generacion de texto, razonamiento generativo, codigo, vision ni audio.

## Casos de uso

- Enrutado de herramientas en asistentes moviles: el modelo selecciona la herramienta adecuada entre hasta 60 candidatas a partir de la consulta del usuario, con una tasa Top-1 del 90,7% y 0 errores Read→Write en el benchmark del autor, y latencias medianas de 8-22 ms.
- Clasificacion de tickets de soporte en aplicaciones iOS/macOS: asignacion zero-shot de categorias (facturacion, incidencia tecnica, reclamacion) sin entrenamiento especifico, ejecutandose localmente sin enviar datos a la nube.
- Moderacion de contenido en dispositivo: clasificacion multi-etiqueta de textos de usuario frente a un conjunto de categorias de riesgo, aprovechando la salida sigmoid y los logits calibrados para fijar umbrales.
- Etiquetado de correos o notas en apps de productividad: categorizacion automatica de elementos con hasta 2048 tokens de contexto, cubriendo mensajes largos.
- Filtrado y priorizacion de notificaciones: decision rapida (latencia inferior a 10 ms en contextos de 128-256 tokens) sobre si una notificacion es relevante para el usuario.
- Clasificacion de documentos en pipelines locales de macOS: procesamiento por lotes de textos de hasta 2048 tokens con la funcion context2048, sin dependencia de servicios externos.
- Decidir si una consulta debe rechazarse o derivarse (offline declines): el benchmark reporta 7/10 rechazos correctos con nombres de herramienta sin descripcion, util para control de alcance en agentes.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Prueba | Resultado |
|---|---|
| Corpus oracle multi-bucket de 20 casos (128-2048 tokens vs PyTorch FP32) | Top-1: 20/20; seleccion multi-etiqueta: 20/20 |
| Error maximo de probabilidad calibrada | 0,01695 (media 0,00379) |
| Routing 60 herramientas con nombres y descripciones (umbral 0,65) | 90,7% Top-1, 96,3% Top-3, 0/33 errores Read→Write, 22,2 ms mediana |
| Routing 60 herramientas con nombres sin descripcion (umbral 0,65) | 85,2% Top-1, 88,9% Top-3, 7/10 rechazos offline, 8,1 ms mediana |
| Latencia mediana GPU por bucket | 128t: 8,5 ms; 256t: 7,9 ms; 512t: 11,0 ms; 1024t: 22,0 ms; 2048t: 66,6 ms |
| Comparacion con FP16 y PyTorch FP32 | Sin perdida de precision en ninguna estrategia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 535,5 MB (535.476.060 bytes), un 43,1% menos que FP16 (941,4 MB).
- Plataforma obligatoria: GPU de Apple Silicon con iOS 27+ o macOS 27+; el modelo no esta pensado para GPU NVIDIA ni CPU generica.
- Colocacion: fijar a GPU con SpecializationOptions(preferredComputeUnitKind: .gpu).
- Cabe en dispositivos Apple Silicon (Mac y iPhone/iPad compatibles con iOS 27+), con un peso de ~0,5 GB.
- Opciones de despliegue: runtime Apple Core AI (libreria coreai); no se indican soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida en GPU Apple Silicon: 7,9-66,6 ms segun longitud de contexto (mediana), con 22,2 ms en el benchmark de routing de 60 herramientas.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GLiClass-v4-Edge-CoreAI (este) | 440M + 5,88M | 2048 tokens | Apple Core AI (.aimodel, INT8) | Apache 2.0 | Solo Apple Silicon, iOS/macOS 27+ |
| knowledgator/gliclass-v4-edge | 440M + 5,88M | No disponible | Pesos upstream (PyTorch) | Apache 2.0 | Modelo base sin cuantizar ni convertir |
| DeBERTa-v3-large (clasificacion) | 440M | 512 tokens tipicos | safetensors | MIT | Requiere fine-tuning para clasificacion; no zero-shot nativo |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de plataforma: requiere GPU de Apple Silicon con iOS 27+ o macOS 27+; no es desplegable en NVIDIA, Linux ni navegador.
- Solo clasificacion: no genera texto ni razona de forma generativa; su uso se limita a scoring de etiquetas.
- Maximo de 64 etiquetas por llamada y batch estatico de 1, lo que limita el throughput en servidor.
- Contexto maximo de 2048 tokens; textos mas largos requieren truncado o segmentacion.
- Idiomas soportados no disponibles en la informacion; no se garantiza cobertura multilingue.
- Riesgo de calibracion: aunque el error maximo medido es 0,01695, los umbrales deben validarse en el dominio de uso.
- El benchmark de routing reporta 0/33 errores Read→Write solo en el escenario con descripciones; con nombres sin descripcion la precision baja al 85,2% Top-1.
- Licencia Apache 2.0 permite uso comercial, pero los pesos derivan de Knowledgator y deben respetarse las condiciones del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/smdesai/GLiClass-v4-Edge-CoreAI
- Modelo base: https://huggingface.co/knowledgator/gliclass-v4-edge
- Checkpoint upstream: 885af1af8a07edf4ed34df83ca0d995ed8201283
