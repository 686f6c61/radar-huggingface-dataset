# Physics-LLM/PhyPDFLayout

## Resumen

PhyPDFLayout es un detector de maquetación de páginas (page-layout detection) especializado en documentos científicos de física. Lo desarrolla el colectivo Physics-LLM como un fine-tune del modelo Heron del proyecto Docling (`docling-project/docling-layout-heron`), que a su vez se basa en la arquitectura RT-DETRv2, un detector de objetos transformer en tiempo real. El modelo resuelve el problema de segmentar una página PDF en regiones semánticas (texto, fórmulas, tablas, figuras, encabezados, etc.) para alimentar pipelines de extracción y análisis documental.

La relevancia del modelo es acotada pero concreta: reduce el conjunto de clases de 17 a 11, descartando categorías poco frecuentes en artículos de física y concentrándose en las que realmente aparecen en papers, actas de congresos, tesis y capítulos de libro. Con 42,8 millones de parámetros y un peso de 0,2 GB, es un modelo pequeño que puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace adecuado para procesar corpus grandes de PDFs sin infraestructura pesada.

El modelo detecta 11 tipos de región: `caption`, `formula`, `list_item`, `page_footer`, `page_header`, `picture`, `section_header`, `table`, `text`, `title` y `document_index`. Está publicado bajo licencia Apache-2.0 y se distribuye en formato safetensors compatible con la librería transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (detector de objetos transformer, base docling-layout-heron) |
| Parámetros totales | 42.877.649 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 544x768 píxeles) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma del texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Heron (`docling-project/docling-layout-heron`), un detector RT-DETRv2. RT-DETRv2 es un detector de objetos basado en transformer que elimina las componentes de post-procesado típicas de los detectores DETR clásicos (como el muestreo de anclas y la supresión de no máximos) y emplea un decodificador transformer con consultas aprendidas para predecir cajas y clases directamente. La entrada se fija en 544 píxeles de ancho por 768 de alto, según `preprocessor_config.json`.

El fine-tune se realizó sobre 828 páginas de 133 documentos de física (papers, actas, tesis y capítulos de libro), divididas por documento en 568 páginas de entrenamiento, 107 de validación y 153 de test. Se entrenó durante 10 épocas con AdamW, schedule coseno, learning rates diferenciados (5e-6 para el backbone, 2e-5 para el encoder, 6e-5 para el decoder y la cabeza), batch efectivo de 4 y semilla 42. Las etiquetas del dataset se repararon con ayuda de modelos grandes de lenguaje (anotador Claude Opus, revisor Sonnet, juez Fable), con los casos ambiguos decididos por el responsable del proyecto. El dataset no se incluye en el repositorio.

Una innovación destacable respecto al modelo base es la reducción de 17 a 11 clases: los pesos de las clases conservadas se obtuvieron recortando (slicing) los del modelo base, lo que preserva el conocimiento previo y evita reentrenar desde cero. El autor advierte que el modelo se entrenó con transformers 5.19.0 y que en la versión 4.x la codificación posicional del encoder se construye de forma distinta para entradas no cuadradas, por lo que hay que construirla en orden row-major como hace la 5.x.

## Capacidades

- Detección de maquetación de páginas PDF en 11 clases de región: `caption`, `formula`, `list_item`, `page_footer`, `page_header`, `picture`, `section_header`, `table`, `text`, `title` y `document_index`.
- Localización de fórmulas matemáticas como región diferenciada, lo que permite aislarlas para su reconocimiento posterior (OCR de fórmulas).
- Detección de tablas y figuras con sus leyendas (`caption`), facilitando la extracción estructurada de contenido científico.
- Identificación de cabeceras y pies de página para su eliminación en el preprocesado.
- Detección de índices (`document_index`) para documentos con tabla de contenidos.
- Salida de cajas delimitadoras con puntuaciones de confianza por clase, compatible con el pipeline `object-detection` de transformers.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión para detección de objetos.
- No tiene capacidades multilingües en el sentido textual; al operar sobre píxeles, es independiente del idioma del documento.

## Casos de uso

- Digitalización de corpus de física: procesar grandes colecciones de PDFs de papers y tesis para segmentar cada página en regiones y alimentar un pipeline de extracción de texto, fórmulas y tablas. El modelo es pequeño (42,8 M de parámetros) y puede ejecutarse en lote sobre miles de páginas sin GPU dedicada.
- Extracción de fórmulas para MathML/LaTeX: usar las cajas de clase `formula` como recorte de entrada a un modelo de reconocimiento de fórmulas (p. ej. un OCR matemático), separando así el problema de localización del de reconocimiento.
- Construcción de bases de datos científicas estructuradas: detectar `table`, `caption` y `section_header` para reconstruir la estructura de un artículo y poblar un índice de tablas y figuras con sus leyendas asociadas.
- Preprocesado para RAG sobre literatura científica: eliminar `page_header` y `page_footer` antes de pasar el texto a un extractor OCR, reduciendo ruido en los chunks que se indexan en un sistema de recuperación.
- Análisis de maquetación de actas de congresos: procesar proceedings con maquetación heterogénea (dos columnas, figuras a ancho completo) y separar `text` de `picture` para reconstruir el orden de lectura.
- Auditoría de tesis y capítulos de libro: verificar la presencia y posición de `title`, `section_header` y `document_index` para validar el cumplimiento de plantillas editoriales.
- Enriquecimiento de visores de PDF: superponer las cajas detectadas en un visor web para permitir navegación por regiones (saltar a la siguiente fórmula o tabla) en un repositorio institucional de física.

## Benchmarks y rendimiento

Resultados sobre 153 páginas de test, con umbral de puntuación 0,35:

| Métrica | Valor |
|---|---|
| AP | 0,945 |
| AP50 | 0,993 |
| AP75 | 0,980 |
| Precision | 0,909 |
| Recall | 0,991 |
| F1 | 0,949 |

El autor advierte que la semilla 42 se eligió sobre la 43 utilizando los resultados del conjunto de test, por lo que estas cifras deben leerse como ligeramente optimistas. No se han publicado comparaciones con otros detectores de maquetación en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (42,8 M de parámetros, pesos de 0,2 GB); con entrada de 544x768 las activaciones son reducidas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 o H100, aunque no necesita ninguna de las grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para procesamiento por lotes (el throughput será menor pero viable para corpus de miles de páginas).
- Opciones de despliegue: transformers (versión 5.x recomendada; en 4.x hay que ajustar la codificación posicional del encoder), pipeline `object-detection`; también puede exportarse a ONNX o TensorRT para inferencia acelerada, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyPDFLayout | 42,8 M | 11 | 544x768 px | Apache-2.0 | Hugging Face |
| docling-layout-heron (base) | no disponible | 17 | no disponible | Apache-2.0 | Hugging Face (docling-project) |
| Otros detectores de maquetación (p. ej. LayoutLMv3, DiT) | no disponible | variable | variable | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el modelo base Heron es la referencia directa y comparte arquitectura, diferenciándose en el número de clases y en el dominio de especialización (física).

## Limitaciones y advertencias

- Dominio estrecho: entrenado solo con 828 páginas de física; el rendimiento en otros dominios (medicina, derecho, prensa) no está evaluado y probablemente sea inferior.
- Las métricas de test son ligeramente optimistas porque la semilla se eligió con los resultados de test.
- El dataset de entrenamiento no se publica, lo que dificulta la reproducibilidad y la auditoría de sesgos.
- Las etiquetas se repararon con ayuda de modelos de lenguaje, lo que introduce posibles errores sistemáticos heredados del anotador.
- El modelo solo detecta regiones; no extrae texto, no reconoce fórmulas ni interpreta tablas. Las cifras de la aplicación completa dependen del post-procesado, que no forma parte de los pesos.
- Incompatibilidad potencial con transformers 4.x: la codificación posicional del encoder para entradas no cuadradas difiere de la 5.x y hay que construirla en orden row-major; usar la versión 5.x evita el problema.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Heron conviene revisar también las condiciones del modelo base y de los datos originales de Docling.
- Riesgo de falsos positivos en páginas con maquetación atípica (pósters, figuras a sangre, escaneos de baja calidad), no cuantificado en la model card.
- No disponible información sobre sesgos demográficos o geográficos; al ser un detector de maquetación, el riesgo principal es de rendimiento diferencial por tipo de documento, no de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Physics-LLM/PhyPDFLayout
- Modelo base Heron: https://huggingface.co/docling-project/docling-layout-heron
- Proyecto Docling: https://github.com/docling-project/docling
- Repositorio del autor: https://huggingface.co/Physics-LLM
