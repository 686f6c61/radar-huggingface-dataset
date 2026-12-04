# Serkan007/PaddleOCR-VL-1.6

## Resumen

PaddleOCR-VL-1.6 es un modelo de visión-lenguaje especializado en el análisis y la extracción de información de documentos, desarrollado por el equipo de PaddleOCR (PaddlePaddle). A diferencia de los VL generalistas, está diseñado específicamente para tareas de document parsing: reconocimiento óptico de caracteres (OCR), detección de layout, extracción de tablas, fórmulas, gráficos y sellos, así como text spotting. El modelo combina un backbone visual con un componente de lenguaje basado en la familia ERNIE 4.5, según indican las etiquetas de la model card.

Con aproximadamente 958,6 millones de parámetros (dato real de los pesos en safetensors) y un repositorio de 1,9 GB, se posiciona como un modelo de tamaño medio que puede desplegarse en hardware modesto. Su licencia Apache 2.0 y su soporte para inglés, chino y otros idiomas lo hacen atractivo para pipelines de digitalización documental en producción. La versión 1.6 introduce, según el título de la model card, técnicas de "refinamiento de regiones suboptimizadas" y "post-entrenamiento progresivo" para mejorar la precisión en zonas difíciles del documento.

La relevancia actual radica en la creciente demanda de automatización de procesos documentales (facturas, formularios, informes técnicos) donde los modelos OCR tradicionales se quedan cortos ante layouts complejos y contenido mixto (texto, tablas, fórmulas). PaddleOCR-VL-1.6 aborda este problema con un único modelo conversacional image-to-text que unifica múltiples subtareas de parsing.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (backbone visual + componente de lenguaje ERNIE 4.5, según etiquetas de la model card) |
| Parametros totales | 958.588.736 (~958,6 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, librería PaddleOCR) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas: se trata de un modelo image-text-to-text con pipeline `image-to-text`, construido sobre PaddlePaddle y con un componente de lenguaje asociado a ERNIE 4.5. La model card menciona dos innovaciones de entrenamiento en su título: "Under-Optimized Region Refinement" (refinamiento de regiones suboptimizadas) y "Progressive Post-Training" (post-entrenamiento progresivo), que sugerirían un enfoque de entrenamiento por etapas orientado a mejorar el rendimiento en regiones del documento que el modelo inicialmente procesa peor (texto denso, tablas complejas, sellos). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El modelo requiere `custom_code` y la librería PaddleOCR para su carga, lo que implica que no es un transformer estándar cargable directamente con `transformers` sin código personalizado. El repositorio ocupa 1,9 GB, coherente con los ~958 M de parámetros en precisión de 16 bits.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Análisis de layout: identificación de bloques de texto, columnas, encabezados y estructura de página.
- Extracción de tablas, incluyendo estructura y contenido.
- Reconocimiento de fórmulas matemáticas.
- Interpretación de gráficos y charts.
- Detección y lectura de sellos (seals).
- Text spotting: localización y transcripción de texto en la imagen.
- Document parsing conversacional (pipeline image-text-to-text).
- Soporte multilingüe: inglés, chino y otros idiomas (etiqueta "multilingual").
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo extrae texto, tablas de líneas de detalle y sellos de documentos escaneados, unificando OCR y parsing de estructura en una sola pasada.
- Procesamiento de informes técnicos con fórmulas: gracias al reconocimiento de fórmulas, puede convertir documentos científicos o de ingeniería en texto estructurado para su indexación.
- Extracción de tablas de estados financieros: la capacidad de table parsing permite convertir tablas de PDFs en CSV o JSON para análisis posterior.
- Automatización de archivo documental: clasificación y transcripción de lotes de documentos heterogéneos (formularios, cartas, certificados) con detección de layout.
- Lectura de documentos con sellos oficiales: la detección de seals es útil en validación de contratos, certificados y documentación administrativa.
- Pipelines RAG sobre documentos escaneados: el modelo alimenta bases vectoriales con texto limpio y estructura preservada a partir de PDFs e imágenes.
- Digitalización multilingüe: documentos en inglés y chino (y otros idiomas) pueden procesarse con un único modelo, simplificando despliegues internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~958 M de parámetros, en FP16 requiere aproximadamente 1,9 GB solo para pesos; en FP32 unos 3,8 GB. Con overhead de activaciones y procesamiento de imagen, se estima un rango de 4-8 GB de VRAM, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer modernas (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más, aunque no confirmado oficialmente.
- Opciones de despliegue: la librería indicada es PaddleOCR; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. El despliegue requeriría el stack PaddlePaddle con `custom_code`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| PaddleOCR-VL-1.6 | ~958 M | no disponible | Apache 2.0 | Document parsing especializado (OCR, layout, tablas, fórmulas, sellos) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; al estar entrenado principalmente con datos en inglés y chino, el rendimiento en otros idiomas puede ser inferior.
- Riesgo de alucinación inherente a los modelos generativos: puede transcribir texto inexistente o inventar contenido en regiones de baja calidad o ruidosas.
- La longitud de contexto no está documentada, lo que dificulta planificar el procesamiento de documentos muy extensos o de múltiples páginas en una sola llamada.
- Requiere `custom_code` y la librería PaddleOCR, lo que limita la portabilidad frente a modelos estándar de `transformers` y puede complicar el despliegue en infraestructuras no basadas en PaddlePaddle.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las dependencias de PaddlePaddle y el código personalizado asociado.
- El número de descargas (16) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria; el repositorio parece una réplica no oficial (autor "Serkan007") del modelo original de PaddlePaddle, por lo que se recomienda verificar la integridad de los pesos antes de usarlos en producción.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su uso en flujos agénticos sin validación previa.

## Enlaces

- Hugging Face (réplica): https://huggingface.co/Serkan007/PaddleOCR-VL-1.6
- Hugging Face (original, referenciado en la model card): https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Repositorio GitHub de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- ModelScope: https://modelscope.cn/models/PaddlePaddle/PaddleOCR-VL-1.6
- Paper (referencia arXiv citada en las etiquetas): arxiv:2606.03264
