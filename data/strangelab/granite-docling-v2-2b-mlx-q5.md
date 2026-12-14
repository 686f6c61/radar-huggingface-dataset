# strangelab/granite-docling-v2-2b-mlx-q5

## Resumen

Granite Docling V2 2B MLX Q5 es una cuantización de 5 bits del modelo multimodal ibm-granite/granite-docling-v2-2b, publicada por el usuario strangelab. El modelo original lo desarrolla IBM dentro del ecosistema Docling, una herramienta de código abierto para la conversión y el parseo de documentos, y está especializado en la extracción de estructura y contenido a partir de imágenes de páginas: tablas, texto, fórmulas y layout general. Esta versión concreta está empaquetada en formato MLX para ejecutarse de forma local en Apple Silicon, con pesos de lenguaje en 5 bits y embeddings de tokens atados en 6 bits, mientras que las 463 tensores de visión en BF16 se mantienen idénticos al release de IBM.

El problema que resuelve es el de procesar documentos PDF de forma local en Mac sin depender de servicios en la nube ni de GPUs dedicadas de gran tamaño. Con un archivo principal de 2,163 GB, un 22,2 % más pequeño que los pesos MLX de 8 bits de IBM (2,779 GB), el modelo cabe en equipos con memoria unificada modesta y se integra en el pipeline VLM de Docling 2.156.0 mediante mlx-vlm 0.8.1. La relevancia actual está en la demanda de extracción documental reproducible y auditable en entornos de escritorio, especialmente para tablas densas donde la colocación exacta de cada valor en su celda es crítica.

La ficha se centra en esta cuantización concreta y no en el modelo base, por lo que los datos de arquitectura, entrenamiento y benchmarks generales del checkpoint original no están disponibles en la información proporcionada. Sí se incluyen las mediciones empíricas que el autor publica sobre extracción de tablas, que son el principal argumento de esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text basada en la familia Granite (detalle interno no disponible); pesos de visión BF16 y lenguaje cuantizado |
| Parametros totales | No disponible con verificación; el nombre del modelo indica 2B |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5 en pesos de lenguaje (5 bits), embeddings de tokens atados en 6 bits, visión en BF16; pesos de 4 bits mencionados en los tags |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 2,2 GB, archivo principal de 2,163 GB |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Granite de IBM y se presenta como un modelo image-text-to-text orientado al parseo de documentos, con un pipeline VLM que recibe imágenes de página y genera representaciones estructuradas (DocLang) que Docling convierte a Markdown y a objetos de tabla. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

Esta variante concreta no reentrena el modelo: aplica cuantización sobre el checkpoint Apache-2.0 de IBM. Los pesos de lenguaje se reducen a 5 bits y los embeddings de tokens atados a 6 bits, mientras que los 463 tensores de visión en BF16 se conservan byte a byte respecto al release MLX de 8 bits de IBM. El autor indica que el paquete funciona sin el drafter MTP opcional de Docling, lo que simplifica el despliegue en Apple Silicon a costa de renunciar a la decodificación especulativa que ese componente podría aportar.

## Capacidades

- Extracción de estructura documental: conversión de imágenes de página PDF a Markdown y a tablas estructuradas mediante Docling.
- Reconocimiento de tablas: reconstrucción de filas, columnas y colocación de valores en celdas, incluyendo tablas anchas de hasta 39 columnas.
- Comprensión image-text-to-text: el pipeline declarado es multimodal, con entrada de imagen y salida de texto estructurado.
- Soporte de DocLang: el modelo está etiquetado para el lenguaje intermedio de Docling, lo que permite exportar a Markdown y a objetos de tabla.
- Ejecución local en Apple Silicon mediante MLX y mlx-vlm.
- Conservación de puntuación decimal impresa en valores numéricos, según las mediciones del autor en tablas del INSEE.
- No hay información disponible sobre tool calling, function calling, razonamiento multi-paso, agentes o modo thinking en la documentación proporcionada.

## Casos de uso

- Extracción de tablas financieras y de precios: el modelo puede procesar recortes de PDF de organismos estadísticos, como las tablas mensuales y anuales del INSEE, y devolver los valores numéricos en su celda correcta conservando la puntuación decimal. Es adecuado porque el autor midió 295 de 305 valores numéricos correctamente colocados en cuatro recortes a 180 DPI con cinco a siete columnas.
- Digitalización de artículos científicos con tablas densas: se usaría el pipeline VLM de Docling para convertir páginas de artículos en Markdown y extraer tablas de muchas columnas, verificando después la colocación celda a celda en las tablas más anchas, donde el autor reporta la mayor parte de los errores.
- Automatización de ingesta documental en escritorio Mac: un flujo local con Docling 2.156.0 y mlx-vlm 0.8.1 permite convertir PDF sin enviar documentos a la nube, algo relevante para material con datos sensibles o para entornos sin conectividad.
- Preprocesado para pipelines de RAG: las tablas y el texto exportados a Markdown pueden alimentar un indexador vectorial; el modelo aporta la capa de estructura necesaria para que las tablas no se conviertan en texto plano ilegible.
- Auditoría y control de calidad de conversiones: al ser una cuantización más pequeña que el release de 8 bits, sirve para generar una primera conversión rápida y comparar después las celdas dudosas contra el PDF original, reservando el modelo de mayor precisión para las tablas conflictivas.
- Prototipado y evaluación de Docling en equipos de desarrollo: el paquete se descarga con `hf download` y se integra mediante `VlmConvertOptions.from_preset("granite_docling_v2_2b")`, lo que facilita probar el pipeline completo en un portátil antes de desplegar en infraestructura mayor.
- Procesamiento por lotes de informes y formularios administrativos: con un archivo de pesos de 2,163 GB, el modelo puede mantenerse cargado en memoria unificada mientras se recorren lotes de PDF, aunque el rendimiento concreto no está documentado.

## Benchmarks y rendimiento

Los datos siguientes son mediciones del autor de la cuantización, no verificadas de forma independiente, y comparan esta variante con el release MLX de 8 bits de IBM y con un archivo MLX de 6 bits público. Todas las pruebas usaron Docling 2.156.0 con MTP desactivado.

| Prueba | IBM MLX 8-bit | Esta variante Q5 | MLX 6-bit público |
|---|---:|---:|---:|
| Encuesta reportada (valores correctos) | 113/114 | 113/114 | 113/114 |
| 15 tablas de artículos nuevas | 568/605 | 562/605 | 561/605 |
| Cinco tablas de artículos anteriores | 224/333 | 209/333 | 207/333 |
| Tablas de precios del INSEE (4 recortes) | 295/305 | 295/305 | no disponible |
| Archivo principal de pesos (GB) | 2,779 | 2,163 | no disponible |

El autor señala que las dos tablas del cuerpo de la encuesta mantuvieron su anchura de 39 columnas, mientras que el build público de 6 bits añadió siete columnas a una tabla. Las 15 fallas adicionales en el panel de tablas anteriores provinieron de una única tabla de 37 columnas. En el PDF de ejemplo adjunto, tanto IBM MLX como esta variante devolvieron dos tablas de 9×5 cuando la tabla fuente tenía 10 filas y cuatro columnas, cometiendo el mismo error estructural.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el archivo principal de pesos ocupa 2,163 GB; a ello hay que sumar la memoria del runtime MLX, los tensores de visión en BF16 y el estado de inferencia, aunque la cifra total no está documentada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para cargar el modelo y procesar páginas; el autor no especifica un mínimo de memoria.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no hay información sobre GPUs NVIDIA o AMD para esta variante MLX.
- Opciones de despliegue: MLX mediante mlx-vlm 0.8.1 integrado en Docling 2.156.0, con Python 3.12 y el preset `granite_docling_v2_2b`; el drafter MTP debe desactivarse (`mlx_mtp_drafter: False`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| strangelab/granite-docling-v2-2b-mlx-q5 | 2B (según nombre, sin verificar) | No disponible | Apache-2.0 | safetensors MLX | 2,163 GB; 562/605 en tablas nuevas |
| ibm-granite/granite-docling-v2-2b (MLX 8-bit) | 2B | No disponible | Apache-2.0 | MLX | 2,779 GB; 568/605 en tablas nuevas |
| Build MLX 6-bit público | 2B | No disponible | No disponible | MLX | 561/605 en tablas nuevas; añadió columnas en una tabla de 39 columnas |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: en el panel de cinco tablas anteriores, esta variante coloca 209 de 333 valores frente a 224 de 333 del release de 8 bits de IBM, y las 15 fallas adicionales se concentran en una tabla de 37 columnas.
- El autor recomienda verificar la colocación de celdas contra la fuente en tablas densas donde cada valor individual importa.
- Los errores estructurales persisten: en el PDF de ejemplo, el modelo devuelve dos tablas de 9×5 cuando la fuente tiene 10 filas y cuatro columnas, igual que el release de IBM.
- No hay datos publicados sobre sesgos, riesgo de alucinación, cobertura idiomática ni limitaciones de contexto en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del checkpoint de IBM y conviene revisar los términos del modelo base.
- El paquete está orientado a Apple Silicon y MLX; no es directamente utilizable en otros runtimes sin conversión.
- El rendimiento y la latencia no están documentados, y el número de descargas (89) y de likes (0) indica una adopción todavía muy limitada.
- La etiqueta de 4 bits en los tags no coincide con la descripción de 5 bits de la model card; conviene verificar la configuración exacta antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/granite-docling-v2-2b-mlx-q5
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/granite-docling-v2-2b-mlx-q5/blob/25c0984e34b77046940dee55536dd2ea40c56017/README.md
- Informe de la encuesta: https://github.com/docling-project/docling/issues/5705
- Informe del PDF de ejemplo: https://github.com/docling-project/docling/issues/3698
- Dataset de tablas de artículos: https://huggingface.co/datasets/kensho/PubTables-v2
- Tablas mensuales del INSEE: https://www.insee.fr/fr/statistiques/8726809
- Tablas anuales del INSEE: https://www.insee.fr/fr/statistiques/8726461
- PDF de ejemplo: https://github.com/user-attachments/files/29341447/ScheduleTable.pdf
