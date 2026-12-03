# strangelab/granite-docling-v2-500m-mlx-q6

## Resumen

Granite Docling V2 500M MLX Q6 es una cuantización mixta de 6 y 8 bits del checkpoint oficial de IBM `ibm-granite/granite-docling-v2-500m-mlx`, publicada por el usuario strangelab. El modelo convierte imágenes de páginas de documentos (PDF, escaneos, facturas, formularios) en DocLang, un formato estructurado intermedio que después se puede exportar a Markdown u otros formatos mediante Docling. Está pensado para ejecutarse en Apple silicon a través de MLX, no en GPUs NVIDIA ni en CPU convencional.

La aportación principal de este paquete es la reducción de tamaño: los pesos pasan de 1.087,1 MB (checkpoint original de IBM) a 662,4 MB, un 39,1 % menos, manteniendo el encoder de visión y el enrutador de densidad en sus pesos originales. Solo se cuantizan a 6 bits los pesos del modelo de lenguaje y a 8 bits los embeddings de tokens. El resultado es un modelo de 543,5 millones de parámetros orientado a parsing de documentos con capacidad de reconocimiento de tablas, orden de lectura y estructura de bloques.

Es relevante porque permite ejecutar un parser de documentos especializado en hardware de consumo Apple (MacBook, Mac mini, Mac Studio) sin depender de servicios en la nube, con un pipeline ya integrado en Docling 2.156.0 mediante el preset `granite_docling_v2_500m` y el motor MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de visión + modelo de lenguaje), base Granite Docling V2 500M |
| Parametros totales | 543.529.218 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 6 bits en pesos del LM, 8 bits en embeddings de tokens; encoder de visión y density router sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 0,7 GB, fichero de pesos de 662,4 MB |
| Libreria | mlx (mlx-vlm >= 0.8.1) |
| Pipeline | image-text-to-text |
| Salida | DocLang (deserializable con docling-core) |
| Revision fijada en ejemplos | e1c38d5b214d0d514b08391062c0112abaccdb0f |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint oficial de IBM, no un entrenamiento nuevo. La arquitectura subyacente es la de Granite Docling V2 500M: un encoder de visión que procesa la imagen de la página en tiles, un enrutador de densidad (density router) que decide automáticamente el nivel de detalle de procesamiento, y un modelo de lenguaje que genera la secuencia DocLang. El paquete de strangelab conserva intactos el encoder de visión y el enrutador; solo aplica cuantización al LM (6 bits) y a los embeddings (8 bits).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Esos datos corresponden al modelo base de IBM y deben consultarse en su model card original. Una innovación destacable del ecosistema es el soporte de MTP (multi-token prediction) drafter en el checkpoint original de IBM, que este paquete no incluye: los ejemplos de Docling desactivan explícitamente `mlx_mtp_drafter`.

## Capacidades

- Conversión de imágenes de páginas a DocLang, formato estructurado intermedio de Docling.
- Reconocimiento de tablas, incluyendo recuento de tablas anotadas y celdas numéricas.
- Determinación del orden de lectura (reading order) de bloques y frases.
- Enrutamiento automático de densidad (`fine_route="auto"`) para ajustar el detalle de procesamiento por página.
- Exportación posterior a Markdown mediante `DocLangDocDeserializer` de docling-core.
- Integración con el pipeline VLM de Docling 2.156.0 mediante `VlmConvertOptions.from_preset("granite_docling_v2_500m")`.
- Procesamiento por página individual o por rangos de páginas de un PDF.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking en la información disponible.

## Casos de uso

- Digitalización de facturas y albaranes en macOS: el modelo convierte cada página en DocLang y se exporta a Markdown para extraer importes, fechas y líneas de detalle. Es adecuado por su tamaño reducido y su capacidad de reconocimiento de tablas numéricas.
- Parsing de documentos administrativos públicos: el ejemplo verificado con la factura de contratación noruega (Docling issue #2204) demuestra que mantiene el orden de lectura de frases reportadas en la página 5.
- Extracción de tablas en informes técnicos: en 16 páginas de OmniDocBench conservó las 666 celdas numéricas que el checkpoint original colocaba correctamente, lo que lo hace apto para pipelines de extracción tabular.
- Preprocesado de corpus para RAG: convertir PDFs a Markdown estructurado antes de indexar en un sistema de recuperación, ejecutándose localmente en un Mac sin enviar documentos a la nube.
- Automatización de flujos documentales en equipos con hardware Apple: integración en scripts de Docling para procesar lotes de PDFs con `page_range` y liberar el pipeline MLX al terminar.
- Verificación de maquetación en documentos con tablas anchas y cabeceras rotadas: útil para detectar problemas de asignación de columnas antes de confiar en la salida compacta (ver limitaciones).
- Prototipado rápido en investigación sobre parsing de documentos: al ser un paquete de 662 MB con licencia Apache 2.0, se puede iterar localmente sin coste de inferencia.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones cualitativas y de conteo realizadas por el autor, no benchmarks estándar con puntuaciones:

| Prueba | Resultado |
|---|---|
| OmniDocBench, 16 páginas reservadas | DocLang válido y recuento de tablas coincidente con las anotaciones en ambos checkpoints |
| Celdas numéricas (OmniDocBench) | 666 celdas doradas conservadas correctamente |
| Pares vecinos anotados (OmniDocBench) | 0 inversiones de 198 pares; el checkpoint original emparejó 205 pares |
| Factura noruega, página 5 (issue #2204) | Las cuatro frases reportadas en orden correcto en ambos checkpoints; una palabra de un encabezado se leyó distinto |
| Imagen de encuesta 1000 × 750 (issue #5705) | 9 columnas detectadas con densidad automática y forzada, frente a 39 columnas del checkpoint original de IBM |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni métricas estándar de benchmarks de lenguaje en la información disponible, lo cual es esperable en un modelo especializado en parsing de documentos.

## Requisitos de hardware

- VRAM/unified memory estimada: el fichero de pesos ocupa 662,4 MB; con overhead de MLX y el encoder de visión, el consumo real es de unos pocos GB de memoria unificada, aunque no se especifica una cifra exacta.
- GPU recomendadas: exclusivamente Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No hay soporte documentado para CUDA.
- Cabe en cualquier Mac moderno con memoria unificada suficiente; no requiere GPU dedicada.
- Opciones de despliegue: `mlx-vlm >= 0.8.1` para inferencia directa; Docling 2.156.0 con `MlxVlmEngineOptions` y `VlmEngineType.MLX` para pipelines de PDF. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| strangelab/granite-docling-v2-500m-mlx-q6 | 543,5 M | no disponible | safetensors MLX, 662,4 MB | Apache 2.0 | Apple silicon |
| ibm-granite/granite-docling-v2-500m-mlx | 543,5 M | no disponible | safetensors MLX, 1.087,1 MB | Apache 2.0 | Apple silicon |
| Granite Docling V2 500M (checkpoint original de IBM, otras variantes) | 543,5 M | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye otros parsers de documentos comparables con datos verificables. No se dispone de métricas cruzadas con alternativas como Donut, Nougat o similares.

## Limitaciones y advertencias

- Solo funciona en Apple silicon mediante MLX; no es desplegable en CUDA ni en CPU convencional.
- No incluye el MTP drafter del checkpoint original de IBM, por lo que se pierde la decodificación especulativa y el rendimiento puede ser menor en generación larga.
- En tablas anchas con cabeceras rotadas (imagen de 1000 × 750 del issue #5705) produce 9 columnas frente a las 39 del checkpoint original; hay que verificar la asignación de columnas antes de confiar en la salida compacta.
- En la factura noruega, una palabra de un encabezado se leyó de forma distinta al checkpoint original.
- Los límites de contexto y los idiomas soportados no están documentados en este paquete; deben consultarse en la model card de IBM.
- Riesgo de alucinación en documentos con maquetación atípica, tablas anidadas o texto manuscrito: no se documenta evaluación en esos escenarios.
- La evaluación se basa en 16 páginas de OmniDocBench y casos puntuales de issues de Docling, no en un conjunto amplio y representativo.
- Aunque la licencia es Apache 2.0, conviene revisar la model card del modelo base de IBM por si hubiera restricciones adicionales de uso.
- El paquete tiene 63 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/granite-docling-v2-500m-mlx-q6
- Checkpoint original de IBM: https://huggingface.co/ibm-granite/granite-docling-v2-500m-mlx/tree/70a6d1f26caf56851ffd0d58af68459044477492
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
- Issue de Docling #2204 (factura noruega): https://github.com/docling-project/docling/issues/2204
- Issue de Docling #5705 (tabla ancha con cabeceras rotadas): https://github.com/docling-project/docling/issues/5705
- PDF de ejemplo (factura de contratación): https://kudos.dfo.no/dokument/c4bd8fc0-88c7-4cbc-8323-a29a4bd49f07/filer/48fbc753-7593-44e9-a84b-e8139a3aa6f6.pdf
