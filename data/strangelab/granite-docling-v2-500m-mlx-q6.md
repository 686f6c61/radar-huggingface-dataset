# strangelab/granite-docling-v2-500m-mlx-q6

## Resumen

Granite Docling V2 500M MLX Q6 es una cuantización de 6 bits del checkpoint oficial de IBM `ibm-granite/granite-docling-v2-500m-mlx`, publicada por el usuario strangelab. El modelo original es un modelo vision-language de 500 millones de parámetros especializado en el análisis de documentos: convierte páginas de PDF e imágenes en texto estructurado y tablas en formato DocLang, un formato intermedio que Docling puede deserializar a Markdown, HTML o JSON. Esta versión cuantizada reduce el peso de los pesos de 1,09 GB a 662,4 MB (un 39,1 % menos), manteniendo el codificador visual y el enrutador de densidad automática en sus pesos originales.

La relevancia de esta ficha radica en que permite ejecutar el pipeline de Docling sobre Apple Silicon con `mlx-vlm`, sin necesidad de GPUs NVIDIA ni de infraestructura en la nube. El modelo está pensado para tareas de extracción de tablas, reconocimiento de orden de lectura y conversión de documentos escaneados a Markdown, y su licencia Apache 2.0 facilita el uso comercial.

El autor reporta que la cuantización conserva las 666 celdas numéricas correctas que el checkpoint original acierta en 16 páginas de OmniDocBench, aunque advierte de una regresión en tablas anchas con cabeceras rotadas, donde el modelo compacto devuelve 9 columnas frente a las 39 del original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Granite Docling V2, codificador visual + decoder de lenguaje) |
| Parámetros totales | 543.529.218 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits mixto 6/8-bit (pesos 662,4 MB); codificador visual y enrutador de densidad en precisión original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización 6-bit |

## Arquitectura y entrenamiento

El modelo base es Granite Docling V2 500M de IBM, un modelo image-text-to-text que combina un codificador visual con un decoder de lenguaje para producir DocLang, un formato estructurado que captura bloques de texto, tablas, orden de lectura y coordenadas. Incluye un mecanismo de enrutamiento automático de densidad (`fine_route`) que decide la resolución de procesamiento según la página, y un drafter MTP opcional para decodificación especulativa que esta cuantización no incluye.

Esta ficha no dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card remite a la model card original de IBM para los detalles de entrenamiento y limitaciones. La innovación principal de esta publicación es la cuantización mixta 6/8-bit con MLX, que reduce el peso un 39,1 % preservando el codificador visual y el enrutador de densidad en sus pesos originales.

## Capacidades

- Conversión de páginas de PDF e imágenes a texto estructurado en formato DocLang.
- Extracción y reconocimiento de tablas, incluyendo estructura de filas y columnas.
- Reconocimiento del orden de lectura en documentos con maquetación compleja.
- Deserialización a Markdown mediante `DocLangDocDeserializer` de `docling-core`.
- Integración con el pipeline VLM de Docling 2.156.0 en Apple Silicon.
- Enrutamiento automático de densidad (`fine_route="auto"`) para adaptar la resolución por página.
- Ejecución local en Apple Silicon mediante `mlx-vlm>=0.8.1`.
- No se ha documentado soporte de tool calling, agentes multi-paso ni otras capacidades generales de chat.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo convierte páginas de PDF en Markdown con tablas estructuradas, adecuado para pipelines de contabilidad que necesitan extraer importes y referencias sin OCR manual.
- Procesamiento de documentos de contratación pública: la model card verifica el modelo sobre una factura noruega de procurement, donde conserva los cuatro anclajes de orden de lectura reportados.
- Extracción de tablas en informes financieros: el modelo devuelve tablas con recuentos de filas y columnas que coinciden con las anotaciones en OmniDocBench, útil para ingesta de datos tabulares.
- Archivado y búsqueda documental: al generar DocLang estructurado, permite indexar documentos por bloques y secciones en lugar de por texto plano.
- Ejecución local en portátiles Apple Silicon: con 662,4 MB de pesos, el modelo cabe en memoria unificada de cualquier Mac moderno y permite procesar documentos sin conexión ni envío de datos a la nube.
- Preprocesado para RAG sobre PDFs: la salida Markdown con orden de lectura correcto mejora la calidad de los fragmentos que se indexan en un sistema de recuperación.
- Validación de pipelines de Docling: sirve como checkpoint ligero para probar configuraciones de `VlmPipeline` y `MlxVlmEngineOptions` antes de desplegar el modelo original.

## Benchmarks y rendimiento

| Métrica | IBM 500M MLX (stock) | Compact Q6 |
|---|---|---|
| Celdas numéricas correctas retenidas (16 páginas OmniDocBench) | 666 | 666 |
| Pares vecinos anotados sin invertir (de 198) | 205 pares coincidentes | ninguno invertido de los 198 |
| Columnas en encuesta con cabeceras rotadas (imagen 1000×750) | 39 | 9 |
| Anclajes de orden de lectura (página 5, factura noruega) | 4 | 4 |
| Peso de los pesos | 1,09 GB (referencia) | 662,4 MB |

Los datos proceden de la model card del autor y del fichero `benchmark.json` del repositorio. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo está especializado en análisis de documentos y no en tareas generales de lenguaje.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 1 GB para los pesos en 6 bits, más overhead de activaciones y del codificador visual; se recomienda al menos 4 GB de memoria unificada libre.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPUs NVIDIA ni CUDA.
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Opciones de despliegue: `mlx-vlm>=0.8.1` y Docling 2.156.0 con `MlxVlmEngineOptions` y `VlmEngineType.MLX`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M MLX Q6 (esta ficha) | 543,5 M | no disponible | Análisis de documentos, tablas, DocLang | Apache 2.0 | Hugging Face, MLX |
| IBM Granite Docling V2 500M MLX (stock) | 543,5 M | no disponible | Análisis de documentos, tablas, DocLang | Apache 2.0 | Hugging Face, MLX |
| Docling nativo (sin VLM) | no aplica | no aplica | Conversión de PDF con reglas y OCR | MIT | Docling |
| Otros VLM de documentos de ~500M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al checkpoint original de IBM y al pipeline nativo de Docling, únicos alternativas documentadas en la información disponible. No se dispone de datos de benchmarks comparativos con otros VLM de documentos.

## Limitaciones y advertencias

- Regresión en tablas anchas con cabeceras rotadas: el modelo compacto devuelve 9 columnas frente a las 39 del checkpoint original en la imagen de encuesta reportada en el issue #5705 de Docling. Verificar la asignación de columnas antes de confiar en la salida.
- El drafter MTP opcional no está incluido en este paquete; el ejemplo de Docling lo desactiva explícitamente.
- El texto de salida y los límites de bloque pueden diferir del checkpoint original aunque las métricas agregadas coincidan.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU convencional sin conversión adicional.
- No se dispone de información sobre sesgos, riesgo de alucinación en documentos fuera de distribución ni cobertura de idiomas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card original de IBM para condiciones adicionales del modelo base.
- El modelo está especializado en documentos; no debe usarse como modelo de chat general ni para tareas de razonamiento abierto.
- Requiere fijar la revisión del repositorio (`e1c38d5b...`) en producción para garantizar reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/granite-docling-v2-500m-mlx-q6
- Checkpoint original de IBM: https://huggingface.co/ibm-granite/granite-docling-v2-500m-mlx
- Benchmark del autor: https://huggingface.co/strangelab/granite-docling-v2-500m-mlx-q6/blob/main/benchmark.json
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
- Issue de Docling #2204 (factura noruega): https://github.com/docling-project/docling/issues/2204
- Issue de Docling #5705 (tablas con cabeceras rotadas): https://github.com/docling-project/docling/issues/5705
- Documento de ejemplo (factura de procurement): https://kudos.dfo.no/dokument/c4bd8fc0-88c7-4cbc-8323-a29a4bd49f07/filer/48fbc753-7593-44e9-a84b-e8139a3aa6f6.pdf
- Repositorio Docling: https://github.com/docling-project/docling
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
