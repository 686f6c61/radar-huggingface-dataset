# strangelab/granite-docling-v2-2b-mlx-q5

## Resumen

Granite Docling V2 2B MLX Q5 es una cuantización de 5 bits (con embeddings de tokens atados en 6 bits) del modelo multimodal ibm-granite/granite-docling-v2-2b, publicada por el usuario strangelab para ejecución local en Apple Silicon mediante la librería MLX. El modelo original lo desarrolla IBM Research dentro del proyecto Docling, orientado a la conversión de documentos (PDF, imágenes de páginas, tablas) a Markdown estructurado y a la extracción fiable de tablas, con un pipeline image-text-to-text.

La contribución de esta ficha no es un modelo nuevo sino una variante de pesos más compacta: el archivo principal de pesos ocupa 2,163 GB frente a los 2,779 GB de la versión MLX 8-bit de IBM (un 22,2% menos) y un 7,8% menos que el archivo MLX 6-bit público. Los 463 tensores de visión en BF16 se conservan idénticos byte a byte a los de la release 8-bit de IBM; solo se cuantiza la torre de lenguaje y los embeddings atados.

Es relevante ahora porque permite ejecutar un parser de documentos de 2.200 millones de parámetros en portátiles Mac sin GPU dedicada, con una pérdida de fidelidad medida y acotada en tablas densas. La licencia Apache-2.0 del checkpoint original se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + torre de lenguaje) para image-text-to-text; arquitectura exacta del checkpoint base no detallada en la información disponible |
| Parámetros totales | 2.201.851.376 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Pesos de lenguaje en 5 bits, embeddings de tokens atados en 6 bits, tensores de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El checkpoint base es un modelo multimodal de IBM Granite adaptado a Docling, con pipeline image-text-to-text: recibe una imagen de página (o un PDF rasterizado por Docling) y emite Markdown con estructura de tablas, etiquetas doclang y reconocimiento de tablas. Esta variante Q5 no reentrena nada: parte del checkpoint Apache-2.0 de IBM (revisión 1a542535d21bf6cc423f9b0fa96e94641b65217a) y lo convierte con MLX-VLM 0.8.1.

La innovación técnica de esta publicación es la estrategia de cuantización selectiva: la torre de visión se mantiene en BF16 sin alteración (463 tensores idénticos byte a byte a la release 8-bit de IBM), mientras que la torre de lenguaje se reduce a 5 bits y los embeddings atados a 6 bits. El resultado es un archivo de pesos de 2,163 GB. El autor documenta que el pipeline funciona sin el drafter MTP opcional (mlx_mtp_drafter desactivado), y todas las mediciones de precisión se hicieron con MTP deshabilitado y Docling 2.156.0. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Conversión de PDF e imágenes de página a Markdown estructurado mediante el pipeline VLM de Docling.
- Reconocimiento y reconstrucción de tablas, incluidas tablas anchas (hasta 39 columnas en las pruebas del autor).
- Etiquetado doclang para estructura documental.
- Extracción de valores numéricos preservando la puntuación decimal impresa.
- Inferencia local en Apple Silicon a través de MLX y mlx-vlm.
- Integración con Docling 2.156.0 mediante VlmConvertOptions y el preset granite_docling_v2_2b.
- Soporte conversacional según los tags del repositorio (pipeline image-text-to-text, conversational).
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo thinking.

## Casos de uso

- Digitalización de tablas financieras en Mac: procesar informes mensuales o anuales (por ejemplo, tablas del INSEE) y obtener Markdown con los valores en su celda correcta; el autor midió 295 de 305 valores numéricos correctamente colocados en cuatro recortes a 180 DPI con cinco a siete columnas.
- Extracción de tablas de artículos científicos: convertir tablas de publicaciones (panel PubTables-v2) a estructura Markdown para su revisión; útil cuando se prioriza un archivo pequeño sobre la fidelidad máxima en tablas muy anchas.
- Pipeline de ingesta documental en portátiles de desarrollo: usar Docling con este repo como motor MLX para previsualizar conversiones de PDF antes de enviarlas a un servicio con más recursos.
- Archivado y búsqueda de documentación interna: convertir manuales y horarios (como el PDF de ejemplo del autor) a Markdown para indexación posterior, aceptando posibles errores estructurales en tablas complejas.
- Prototipado de RAG sobre documentos: generar Markdown limpio de PDFs en local para alimentar un índice vectorial sin enviar documentos a la nube.
- Evaluación comparativa de cuantizaciones: servir como brazo Q5 en pruebas de fidelidad de tablas frente a las variantes 8-bit y 6-bit de IBM, con métricas de colocación de celdas ya publicadas por el autor.
- Automatización de extracción de horarios y calendarios: el ejemplo del autor devuelve dos tablas de 9×5 a partir de una tabla fuente de 10 filas y cuatro columnas, lo que sirve para detectar y corregir errores estructurales sistemáticos en el pipeline.

## Benchmarks y rendimiento

Datos publicados por el autor (Docling 2.156.0, MTP desactivado). La métrica exige etiqueta de fila única y misma posición de celda para contar un valor como correcto.

| Entrada | IBM MLX 8-bit | Este paquete Q5 | MLX 6-bit público |
|---|---:|---:|---:|
| Encuesta reportada | 113/114 | 113/114 | 113/114 |
| 15 tablas de artículos nuevas | 568/605 | 562/605 | 561/605 |
| Cinco tablas de artículos anteriores | 224/333 | 209/333 | 207/333 |
| Tablas de precios de consumo INSEE (4 recortes) | 295/305 | 295/305 | no medido |

| Métrica de tamaño | IBM MLX 8-bit | Este paquete Q5 |
|---|---:|---:|
| Archivo principal de pesos | 2,779 GB | 2,163 GB |
| Reducción frente a IBM 8-bit | — | 22,2% |

El autor señala que las 15 fallas adicionales del panel anterior provienen de una única tabla de 37 columnas, y que en la encuesta las dos tablas de cuerpo conservaron su anchura de 39 columnas mientras el build 6-bit público añadió siete columnas a una tabla. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon mediante MLX; no se documenta soporte CUDA en esta variante.
- Tamaño del repo: 2,2 GB; archivo principal de pesos: 2,163 GB, por lo que cabe en Mac con 8 GB de memoria unificada o más, aunque se recomienda 16 GB para margen del pipeline Docling.
- Dependencias fijadas por el autor: Python 3.12, Docling 2.156.0 y mlx-vlm 0.8.1.
- Despliegue mediante el pipeline VlmPipeline de Docling con MlxVlmEngineOptions; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- El drafter MTP opcional debe desactivarse (mlx_mtp_drafter: False) según el ejemplo del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Pesos | Licencia | Contexto | Notas |
|---|---|---:|---|---|---|
| strangelab/granite-docling-v2-2b-mlx-q5 | 2,20 B | 2,163 GB | Apache-2.0 | no disponible | Q5 lenguaje, embeddings 6-bit, visión BF16 |
| IBM granite-docling-v2-2b MLX 8-bit | 2,20 B | 2,779 GB | Apache-2.0 | no disponible | Referencia de máxima fidelidad en las pruebas del autor |
| MLX 6-bit público (no identificado) | 2,20 B | ~2,346 GB (estimado por el 7,8% citado) | no disponible | no disponible | Añadió siete columnas a una tabla de la encuesta |

No se dispone de comparación con otros parsers de documentos en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de fidelidad medible: 562/605 frente a 568/605 en tablas nuevas y 209/333 frente a 224/333 en el panel anterior; el autor recomienda verificar la colocación de celdas en tablas densas donde cada valor importa.
- Errores estructurales sistemáticos: en el PDF de ejemplo, tanto IBM MLX como este paquete devolvieron dos tablas de 9×5 para una fuente de 10 filas y cuatro columnas.
- El build 6-bit público añadió columnas a una tabla de 39 columnas; no se garantiza que esta variante Q5 mantenga siempre la anchura original en tablas muy anchas.
- Solo se documenta ejecución en Apple Silicon con MLX; no hay soporte declarado para CUDA, ROCm ni CPU genérica.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe más allá de lo observado en documentos en inglés y francés.
- Riesgo de alucinación en valores numéricos y estructura de tablas no cuantificado más allá de las métricas de colocación de celdas.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de atribución del checkpoint original de IBM.
- Repositorio con 56 descargas y 0 likes en el momento de la consulta; validación comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/granite-docling-v2-2b-mlx-q5
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Revisión del checkpoint base usada: https://huggingface.co/ibm-granite/granite-docling-v2-2b/tree/1a542535d21bf6cc423f9b0fa96e94641b65217a
- PDF de ejemplo (ScheduleTable): https://github.com/user-attachments/files/29341447/ScheduleTable.pdf
- Informe de la encuesta: https://github.com/docling-project/docling/issues/5705
- Informe del horario: https://github.com/docling-project/docling/issues/3698
- Dataset de tablas de artículos: https://huggingface.co/datasets/kensho/PubTables-v2
- Tablas mensuales del INSEE: https://www.insee.fr/fr/statistiques/8726809
- Tablas anuales del INSEE: https://www.insee.fr/fr/statistiques/8726461
