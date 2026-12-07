# strangelab/granite-docling-v2-500m-mlx-q6

## Resumen

Granite Docling V2 500M MLX Q6 es una cuantización de 6 bits (con capas mixtas 6/8 bits) del checkpoint oficial de IBM `ibm-granite/granite-docling-v2-500m-mlx`, publicada por el usuario strangelab. El modelo original es un modelo visión-lenguaje de ~543 millones de parámetros diseñado específicamente para la conversión de imágenes de páginas de documentos y PDF a texto estructurado en formato DocLang, con especial énfasis en reconocimiento de tablas, orden de lectura y extracción de celdas numéricas. Esta versión cuantizada pesa 662,4 MB, un 39,1 % menos que los pesos MLX originales de IBM, y está pensada para ejecutarse en Apple Silicon mediante la librería `mlx-vlm`.

La relevancia de esta ficha radica en que permite ejecutar un parser de documentos de calidad producción en hardware de consumo Apple (Mac con chip M-series) sin necesidad de GPU dedicada. El modelo conserva intactos el codificador de visión y el enrutador automático de densidad del checkpoint original, y mantiene la compatibilidad con el pipeline VLM de Docling 2.156.0 mediante el preset `granite_docling_v2_500m`.

Es importante señalar que esta no es una ficha de un modelo nuevo entrenado desde cero, sino de una cuantización concreta. Las capacidades, el entrenamiento y las limitaciones heredan del checkpoint base de IBM, mientras que los datos de evaluación propios se refieren únicamente a la comparación entre esta versión compacta y los pesos originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (hereda de Granite Docling V2; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 543.529.218 (dato real de safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits mixto 6/8 bits (MLX); codificador de visión y enrutador de densidad sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 0,7 GB |

## Arquitectura y entrenamiento

El checkpoint base es un modelo visión-lenguaje de IBM orientado a la tarea de conversión de documentos. La información proporcionada no detalla la arquitectura interna (número de capas, dimensión oculta, tipo de atención) ni los datos de entrenamiento del modelo original; para ello debe consultarse la model card de `ibm-granite/granite-docling-v2-500m-mlx`. Lo que sí se documenta en esta ficha es el proceso de cuantización: se aplicó una cuantización mixta de 6/8 bits a los pesos del transformer, manteniendo en precisión original el codificador de visión y el enrutador automático de densidad. Esta decisión de diseño busca preservar la calidad de percepción visual y la lógica de selección de ruta de densidad, que son críticas para el parsing de tablas densas.

Una innovación técnica destacable del ecosistema es el enrutamiento de densidad (`fine_route`), que permite al modelo elegir automáticamente entre una ruta de procesamiento fina y otra más gruesa según la densidad del documento. El paquete incluye la función `predict_fine_route` para calcular esta decisión manualmente. El ejemplo de Docling desactiva el drafter MTP opcional (`mlx_mtp_drafter: False`), que no está incluido en este paquete, lo que sugiere que el modelo base soporta decodificación especulativa con un modelo borrador MTP.

## Capacidades

- Conversión de imágenes de páginas y PDF a texto estructurado en formato DocLang, deserializable a Markdown mediante `DocLangDocDeserializer`.
- Reconocimiento de tablas, incluyendo extracción de celdas numéricas y estructura de columnas.
- Determinación del orden de lectura de bloques de texto.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Enrutamiento automático de densidad para adaptar el procesamiento a la complejidad del documento.
- Integración con el pipeline VLM de Docling para conversión de PDF por rangos de páginas.
- Ejecución en Apple Silicon mediante `mlx-vlm`.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y documentos de procurement: el modelo convierte páginas de PDF a Markdown estructurado conservando el orden de lectura; el ejemplo de la model card usa una factura pública noruega y preserva las anclas de orden de lectura reportadas.
- Extracción de tablas en informes financieros: gracias al reconocimiento de tablas y a la coincidencia de recuento de tablas anotadas en OmniDocBench, es adecuado para pipelines de extracción de datos tabulares donde se requiere conservar celdas numéricas exactas.
- Procesamiento local en Mac para equipos con requisitos de privacidad: al ejecutarse en Apple Silicon con MLX, permite parsear documentos sensibles sin enviarlos a la nube.
- Ingesta de documentación para RAG: la salida DocLang exportable a Markdown encaja directamente en pipelines de chunking y embeddings para bases de conocimiento.
- Conversión por lotes de archivos PDF en flujos Docling: el preset `granite_docling_v2_500m` con `MlxVlmEngineOptions` permite integrar el modelo en un `DocumentConverter` y procesar rangos de páginas.
- Análisis de documentos con tablas anchas y encabezados rotados: aunque con advertencias (ver limitaciones), puede usarse para explorar layout complejo, verificando manualmente las asignaciones de columna.
- Automatización de back-office documental en macOS: al pesar 662,4 MB, cabe en equipos de desarrollo sin GPU dedicada y reduce el coste de infraestructura frente a alternativas en servidor.

## Benchmarks y rendimiento

Los datos de evaluación proporcionados comparan esta cuantización con el checkpoint MLX original de IBM, no con otros modelos del mercado.

| Prueba | Esta versión Q6 | Checkpoint original IBM 500M MLX |
|---|---|---|
| Páginas OmniDocBench evaluadas (held-out) | 16 | 16 |
| DocLang válido y recuento de tablas anotadas | Coincide | Coincide |
| Celdas numéricas correctas (gold-matched) | 666 de 666 | 666 de 666 |
| Pares vecinos anotados invertidos | 0 de 198 | 0 de 198 (205 pares coincidentes) |
| Anclas de orden de lectura en factura noruega (pág. 5) | 4 de 4 en orden | 4 de 4 en orden |
| Tabla ancha con encabezados rotados (imagen 1000×750) | 9 columnas | 39 columnas |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM/unified memory estimada: el paquete pesa 662,4 MB en disco; en memoria unificada de Apple Silicon se requiere espacio para pesos más activaciones y KV cache, no cuantificado en la información disponible.
- GPU recomendadas: Apple Silicon (M-series) con MLX; no se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple Silicon de consumo; para NVIDIA no hay datos.
- Opciones de despliegue: `mlx-vlm>=0.8.1` y Docling `2.156.0` con `MlxVlmEngineOptions`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/granite-docling-v2-500m-mlx-q6 | 543,5 M | no disponible | 6/8 bits MLX | Apache 2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-500m-mlx | 543,5 M (aprox.) | no disponible | pesos MLX originales | Apache 2.0 | Hugging Face |
| Granite Docling V2 500M (formato original, no MLX) | 500 M (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face (IBM) |

La comparativa con modelos de otras familias (por ejemplo, parsers de documentos alternativos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- En tablas anchas con encabezados rotados, esta versión compacta puede devolver menos columnas que el checkpoint original: en la imagen de prueba de 1000×750 devolvió 9 columnas frente a 39 del original. Verificar manualmente la asignación de columnas antes de confiar en la salida.
- El texto y los límites de bloque pueden diferir respecto al checkpoint original, aunque las métricas principales (celdas numéricas, orden de lectura, recuento de tablas) se mantuvieron en la evaluación reportada.
- La evaluación se realizó sobre solo 16 páginas de OmniDocBench, una muestra pequeña; los resultados no garantizan el comportamiento en dominios no representados.
- El drafter MTP opcional no está incluido en este paquete; si se necesita decodificación especulativa, debe usarse otro checkpoint.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá de lo que herede el modelo base.
- Riesgo de alucinación en texto y estructura: no cuantificado en la información disponible.
- Sesgos: no documentados en la información proporcionada; deben consultarse en la model card del checkpoint base de IBM.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones y avisos del modelo base de IBM deben respetarse.
- El modelo está orientado a Apple Silicon; no hay evidencia de funcionamiento en otras plataformas con este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/granite-docling-v2-500m-mlx-q6
- Checkpoint base (IBM): https://huggingface.co/ibm-granite/granite-docling-v2-500m-mlx/tree/70a6d1f26caf56851ffd0d58af68459044477492
- Benchmark del paquete: benchmark.json (referenciado en la model card)
- OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
- Issue Docling #2204 (factura noruega): https://github.com/docling-project/docling/issues/2204
- Issue Docling #5705 (tabla ancha con encabezados rotados): https://github.com/docling-project/docling/issues/5705
- PDF de ejemplo (procurement bill): https://kudos.dfo.no/dokument/c4bd8fc0-88c7-4cbc-8323-a29a4bd49f07/filer/48fbc753-7593-44e9-a84b-e8139a3aa6f6.pdf
