# wesjos/bge-base-zh-v1.5-openvino-fp16

## Resumen

`wesjos/bge-base-zh-v1.5-openvino-fp16` es una conversión no oficial a OpenVINO en precisión fp16 del modelo de embeddings `BAAI/bge-base-zh-v1.5`, publicado por el usuario wesjos. El artefacto incluye el Intermediate Representation (`text_fp16.xml` y `text_fp16.bin`, 203 MB frente a los 391 MB del fp32) junto con un servicio FastAPI compatible con el endpoint `/v1/embeddings` de OpenAI, pensado para inferencia exclusivamente en CPU.

El modelo base es un BERT-base de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención (110 M de parámetros) orientado a recuperación de información y búsqueda semántica, con pool sobre el token CLS y normalización L2. La conversión resulta relevante para desarrolladores que quieren desplegar búsqueda semántica en chino sobre infraestructura sin GPU manteniendo la calidad del original: según las mediciones del autor, las salidas coinciden con el modelo torch fp32 con cosine = 1,000000, mientras que una cuantización int8 con NNCF degradaba la señal de ordenación hasta cosine ~0,31.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, se publicó el 29 de diciembre de 2026 y se distribuye bajo licencia MIT heredada del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, hidden 768, 12 cabezas |
| Parametros totales | 110 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length`) |
| Tipos de cuantizacion | fp16 (única disponible en el repo); int8 probado y descartado por pérdida de calidad (cosine ~0,31) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (`text_fp16.xml` + `text_fp16.bin`); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es una conversión de inferencia, no un modelo entrenado desde cero. Sobre el checkpoint `BAAI/bge-base-zh-v1.5` (BERT-base con 110 M de parámetros) se exportó con `torch.onnx.export` (opset 17, `dynamo=False`, batch y secuencia dinámicos), se convirtió con `ov.convert_model(onnx)` y se guardó con `ov.save_model(..., compress_to_fp16=True)`. El autor señala que `optimum.intel.openvino` fallaba al importarse con transformers 5.19 (falta `transformers.onnx`), por lo que la ruta de conversión es manual y está documentada en `convert.py`.

El pooling es CLS (`pooling_mode_cls_token` en `1_Pooling/config.json`) seguido de normalización L2, con salida en el nodo `sentence_embedding`. La entrada requiere `input_ids`, `attention_mask` y `token_type_ids`. No se documentan detalles del corpus de entrenamiento original de BGE, número de tokens, ni fases de RLHF/DPO; esos datos corresponden al modelo base de BAAI y no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para búsqueda semántica y recuperación de documentos en chino, con soporte secundario de inglés.
- Extracción de características (`feature-extraction`), no generación de texto: el modelo no produce respuestas ni razonamiento.
- Retrieval denso: adecuado para RAG y sistemas de preguntas y respuestas sobre corpus documentales.
- Pooling CLS con normalización L2, listo para similitud coseno.
- Inferencia en CPU mediante OpenVINO con pool de `InferRequest` reutilizables (`EMB_POOL_SIZE`).
- Servicio HTTP compatible con OpenAI: `POST /v1/embeddings` con `model` e `input` (cadena o lista de cadenas), más `GET /health` y `GET /v1/models`.
- Prefijo configurable (`EMB_PREFIX`), vacío por defecto: según el autor, en chino el texto crudo funciona mejor que con prefijo, que debe aplicar la parte llamante.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- **RAG sobre documentación en chino**: indexar los fragmentos (hasta 512 tokens) y vectorizar la consulta con la misma interfaz OpenAI, sustituyendo a un endpoint de embeddings comercial sin cambiar el código cliente.
- **Búsqueda semántica en producción sobre CPU**: el autor mide 39–48 ms por consulta corta en un Xeon Platinum 8275CL con 8 hilos, lo que permite servir búsqueda interactiva sin GPU.
- **Enrutamiento y deduplicación de tickets**: comparar la similitud coseno entre un ticket entrante y un catálogo de incidencias conocidas para asignar categoría o detectar duplicados.
- **Recuperación en comercio electrónico**: con R@1 de 0,89 y MRR 0,924 en el muestreo de EcomRetrieval citado por el autor, puede cubrir búsqueda de producto por consulta en lenguaje natural.
- **Despliegue embebido / edge**: el IR fp16 de 203 MB y la ausencia de dependencia de CUDA permiten distribuirlo en máquinas on-premise o contenedores con solo CPU.
- **Capa compatible con OpenAI**: al exponer `/v1/embeddings`, encaja directamente en clientes y frameworks que ya consumen la API de OpenAI, facilitando migraciones y pruebas A/B.
- **Evaluación offline de ranking**: el par de scripts `convert.py` y `validate.py` sirve para validar que una conversión propia mantiene cosine = 1,0 frente al modelo torch antes de desplegarla.

## Benchmarks y rendimiento

El autor publica dos conjuntos de mediciones propias en la model card; no se han publicado resultados de benchmarks oficiales del modelo base en la información disponible.

Precisión frente a torch fp32 (6 frases, incluida una de 810 tokens):

| Metrica | Valor |
|---|---|
| Cosine por frase | 1,000000 |
| Cosine con int8 (NNCF) | ~0,31 (mínimo 0,19), descartado |

Calidad de recuperación en chino (mini-evaluación propia sobre C-MTEB, 200 consultas / 1700 documentos):

| Benchmark | Metrica | Valor |
|---|---|---|
| EcomRetrieval | R@1 | 0,89 |
| EcomRetrieval | MRR | 0,924 |
| T2Retrieval | R@1 | 0,93 |
| EcomRetrieval (embeddinggemma-2-int8, referencia) | R@1 | 0,665 |
| EcomRetrieval (embeddinggemma-2-int8, referencia) | MRR | 0,754 |

Latencia y throughput (Xeon Platinum 8275CL, 8 hilos, hint por defecto de OpenVINO):

| Escenario | Tiempo |
|---|---|
| Consulta corta individual | 39–48 ms (medido 44 ms) |
| Lote de 16 | 0,72 s |
| 4 concurrentes | máximo 0,18 s |
| 6 concurrentes | máximo 0,27 s |
| 8 concurrentes | máximo 0,34 s |
| Throughput con pool de hilos | ~22 req/s, satura ~5,8 núcleos |

## Requisitos de hardware

- No requiere GPU: la conversión está pensada para inferencia en CPU con OpenVINO.
- El IR fp16 ocupa 203 MB en disco; el tokenizer y configuración añaden un peso mínimo (el repo completo son 0,2 GB). El consumo de RAM depende del número de `InferRequest` en el pool (`EMB_POOL_SIZE`), no detallado en la documentación.
- Medido sobre Xeon Platinum 8275CL con 8 hilos; no se aportan datos para consumer GPU.
- Opciones de despliegue: OpenVINO Runtime + FastAPI/Uvicorn (`service.py`), o integración directa en aplicaciones Python usando `ov.Core` con `text_fp16.xml`. No se documentan despliegues con vLLM, TGI, Ollama ni llama.cpp (este último no aplica a IR de OpenVINO).
- Nota de implementación del autor: un `InferRequest` no es reentrante; hay que crear uno por slot del pool y usar `share_inputs=False`. Compartir un único request provoca `Infer Request is busy` bajo concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| wesjos/bge-base-zh-v1.5-openvino-fp16 | 110 M | 512 | OpenVINO IR fp16 | MIT | Servicio OpenAI compatible; R@1 0,89 en EcomRetrieval |
| BAAI/bge-base-zh-v1.5 | 110 M | 512 | PyTorch (safetensors) | MIT | Modelo base original; requiere PyTorch/transformers |
| embeddinggemma-2-int8 (referencia de la card) | no disponible | no disponible | no disponible | no disponible | R@1 0,665 y MRR 0,754 en la misma mini-evaluación |
| BAAI/bge-large-zh-v1.5 | no disponible en la informacion | 512 | PyTorch | MIT | Variante de mayor tamaño de la misma familia BGE |

La comparación directa con `BAAI/bge-base-zh-v1.5` se limita a la equivalencia numérica (cosine 1,000000) y al formato de despliegue; no hay datos de rendimiento del original en la información disponible.

## Limitaciones y advertencias

- Conversión no oficial: el rendimiento y la corrección dependen de las mediciones del autor, no de un proceso avalado por BAAI.
- Ventana de 512 tokens: documentos más largos requieren troceado previo y estrategias de agregación de fragmentos.
- Multilingüismo limitado: el modelo base está orientado a chino; solo etiqueta también inglés y no se aportan métricas fuera de chino.
- La cuantización int8 con NNCF degrada gravemente la calidad (cosine ~0,31) por los valores atípicos de las activaciones de BGE; no debe usarse en producción con este modelo.
- Requiere alimentar `token_type_ids` además de `input_ids` y `attention_mask`; omitirlo cambia las salidas frente a la referencia.
- Errores de recuperación: en RAG, un fallo de recuperación propaga alucinaciones al modelo generador posterior; el embedding en sí no genera texto.
- Advertencia de implementación: no reutilizar un único `InferRequest` en concurrencia (el autor reporta `Infer Request is busy`) y usar `share_inputs=False`.
- El throughput satura alrededor de 5,8 núcleos; añadir hilos o tamaño de pool por encima de ese punto no mejora el rendimiento.
- Licencia MIT heredada del modelo base: permite uso comercial, pero la card recuerda que los derechos del modelo original son de BAAI.
- Repositorio sin tracción (0 descargas, 0 likes): no hay validación de la comunidad ni mantenimiento garantizado.

## Enlaces

- [Hugging Face: wesjos/bge-base-zh-v1.5-openvino-fp16](https://huggingface.co/wesjos/bge-base-zh-v1.5-openvino-fp16)
- [Modelo base: BAAI/bge-base-zh-v1.5](https://huggingface.co/BAAI/bge-base-zh-v1.5)
- No se proporcionan otros enlaces (papers, blogs, demos o repositorios) en la información disponible.
