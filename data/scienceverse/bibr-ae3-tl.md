# scienceverse/bibr-ae3-tl

## Resumen

AE3-TL es un modelo de detección de objetos especializado en reconocimiento de estructura de tablas (TSR) en imágenes de páginas de documentos. Desarrollado por el equipo APEX:E3, recibe la imagen de una página y devuelve las coordenadas de sus tablas junto con filas, columnas, cabeceras y celdas combinadas. El modelo está construido sobre una arquitectura de detección tipo DETR (Detection Transformer) en tiempo real, según se desprende del título de su publicación asociada.

La ficha corresponde a `scienceverse/bibr-ae3-tl`, una copia sin modificaciones de un único archivo de pesos del repositorio original `APEXE3HQ/ae3-tl`, creada por scienceverse para garantizar que las instalaciones de la herramienta bibr sigan funcionando si el repositorio original cambia. El archivo distribuido es `weights/ae3tl_pages_v3_ep1_fp32_opset17.onnx` (124 MB, ONNX opset 17, precisión FP32), con SHA-256 verificado.

Es relevante para desarrolladores que necesitan extraer tablas de PDFs científicos de forma reproducible y sin dependencias frágiles de repositorios de terceros. El modelo se entrenó con PubTables-1M y PubTables-v2, y se distribuye bajo licencia Apache 2.0. No es un modelo de lenguaje: no genera texto ni interpreta el contenido de las celdas, solo localiza y estructura la geometría de las tablas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detección de objetos tipo transformer (Detection Transformer, según el título de la publicación); arquitectura exacta no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión por detección, sin contexto textual) |
| Tipos de cuantización | No disponible; el archivo distribuido es FP32 (ONNX opset 17) |
| Idiomas soportados | No disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`ae3tl_pages_v3_ep1_fp32_opset17.onnx`, 124 MB) |

## Arquitectura y entrenamiento

AE3-TL es un detector de objetos basado en transformer aplicado a imágenes de páginas completas. Su tarea es el reconocimiento de estructura de tablas: identifica qué región de la página contiene una tabla y descompone esa región en filas, columnas, cabeceras y celdas combinadas, devolviendo las correspondientes cajas delimitadoras. La model card del repositorio original describe el título de la publicación como "AE3-TL: Faster and More Exact Page-Level Table Extraction with a Real-Time Detection Transformer", lo que apunta a una variante de DETR optimizada para velocidad; los detalles internos de capas, cabezas de detección y función de pérdida no están disponibles en la información proporcionada.

El entrenamiento se realizó sobre dos conjuntos de datos de tablas de documentos científicos: PubTables-1M (`bsmock/pubtables-1m`) y PubTables-v2 (`kensho/PubTables-v2`), ambos bajo licencia CDLA-Permissive-2.0. No se dispone de información sobre número de tokens, composición detallada del dataset, técnicas de ajuste (RLHF, DPO u otras) ni innovaciones técnicas específicas como decodificación especulativa. La única versión de pesos publicada en esta copia es la FP32 en ONNX opset 17.

## Capacidades

- Detección de tablas en imágenes de páginas completas, devolviendo coordenadas de región.
- Reconocimiento de estructura de tabla: filas, columnas, cabeceras y celdas combinadas.
- Salida en formato de detección de objetos (cajas delimitadoras con etiquetas de estructura).
- Ejecución mediante ONNX Runtime, lo que permite despliegue en CPU o GPU según el proveedor de ejecución elegido.
- Modelo de visión puro: no genera texto, no interpreta el contenido de las celdas ni realiza OCR.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües textuales (no aplica).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Extracción de tablas de artículos científicos: bibr alimenta al modelo con la imagen de cada página que contiene una tabla y, a partir de la respuesta, extrae filas, columnas, cabecera y celdas combinadas; el texto de las celdas se obtiene del texto del PDF, nunca del modelo.
- Pipelines de minería de literatura biomédica: procesamiento por lotes de PDFs de PubMed Central para construir bases de datos estructuradas de resultados experimentales a partir de tablas.
- Automatización de revisión sistemática: localización y estructuración de tablas comparativas de estudios para meta-análisis, reduciendo la transcripción manual.
- Digitalización de informes técnicos y financieros: detección de tablas en documentos escaneados o nativos para alimentar sistemas de extracción de datos.
- Integración en herramientas de gestión documental: servicio ONNX Runtime que devuelve la geometría de tablas para que un módulo posterior combine la estructura con el texto del PDF.
- Reproducibilidad en investigación: uso de esta copia con hash SHA-256 fijo para garantizar que los experimentos de extracción de tablas se puedan repetir aunque el repositorio original cambie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo es de 124 MB en FP32, por lo que la inferencia cabe holgadamente en memorias de 2-4 GB; el consumo exacto de activaciones no está disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo es lo bastante pequeño para GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, además de A100 y H100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs de consumo actuales.
- Opciones de despliegue: ONNX Runtime (librería declarada); también es posible usar otros ejecutores de ONNX (por ejemplo, conversiones a TensorRT o ejecución en CPU con el proveedor de CPU de ONNX Runtime). No hay datos sobre vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AE3-TL (copia bibr) | No disponible | No aplica | No disponible | Apache 2.0 | ONNX en Hugging Face |
| Alternativas de TSR | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo localiza y estructura tablas; no lee ni interpreta el contenido de las celdas. Cualquier extracción de texto debe hacerse desde el PDF, como hace bibr.
- La model card de bibr remite a `LIMITATIONS.md`, donde se documenta la frecuencia con la que las tablas se siguen leyendo incorrectamente; ese dato no está incluido en la información proporcionada.
- Esta copia es una réplica textual de un archivo del repositorio original; para cualquier uso distinto de bibr se recomienda acudir al repositorio original `APEXE3HQ/ae3-tl`, que incluye el segundo modelo, el código del autor y las puntuaciones.
- La licencia Apache 2.0 se aplica a los pesos y al código según el autor desde el 4 de noviembre de 2026; algunos archivos antiguos del repositorio original aún indican términos anteriores.
- Los datos de entrenamiento (PubTables-1M y PubTables-v2) están bajo CDLA-Permissive-2.0; conviene revisar los términos de uso comercial de esos datasets en producciones que reentrenen o deriven modelos.
- No hay información sobre sesgos, idiomas ni riesgos de alucinación en sentido textual, ya que el modelo no genera texto.
- bibr y scienceverse no tienen relación con APEX:E3.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/scienceverse/bibr-ae3-tl
- Repositorio original del modelo: https://huggingface.co/APEXE3HQ/ae3-tl
- Commit copiado: https://huggingface.co/APEXE3HQ/ae3-tl/tree/d48bccd05164f70bdb6442476c6d4da93569ab08
- Herramienta bibr: https://github.com/scienceverse/bibr
- Limitaciones de bibr: https://github.com/scienceverse/bibr/blob/main/LIMITATIONS.md
- Código del autor: https://github.com/apexe3/ae3-table-extract
- Avisos de terceros del autor: https://github.com/apexe3/ae3-table-extract/blob/7244e570/ae3-gpu-setup/ae3-tl-build/THIRD_PARTY_NOTICES.md
- Publicación AE3-TL (2026): https://github.com/apexe3/ae3-table-extract/blob/main/AE3-TL_2026.pdf
- Dataset PubTables-1M: https://huggingface.co/datasets/bsmock/pubtables-1m
- Dataset PubTables-v2: https://huggingface.co/datasets/kensho/PubTables-v2
