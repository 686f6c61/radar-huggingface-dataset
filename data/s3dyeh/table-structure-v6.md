# s3dyeh/table-structure-v6

## Resumen

S3DYEH Table Structure V6 es un modelo de reconocimiento de estructura de tablas en documentos, exportado en formato ONNX a partir de una versión ajustada de `microsoft/table-transformer-structure-recognition-v1.1-all`. Lo desarrolla el usuario s3dyeh y está pensado para documentos en árabe e inglés con texto nativo en PDF. El modelo detecta regiones de tabla, filas, columnas, cabeceras de columna, cabeceras de fila proyectadas y celdas con spanning (celdas combinadas).

No genera texto: es un modelo de detección de objetos sobre imágenes de página que produce logits de detección y cajas delimitadoras normalizadas. La reconstrucción final de la tabla se realiza en la librería Python S3DYEH, que combina las detecciones visuales con el texto de origen del PDF, la geometría del documento y evidencia numérica. Es relevante ahora porque el parsing fiable de tablas en PDF sigue siendo un cuello de botella en pipelines de extracción documental, y esta versión ofrece un checkpoint pequeño (repo de 0,1 GB) ejecutable en CPU.

El modelo se publica bajo licencia MIT, con pesos ONNX y ficheros de configuración asociados (`model_config.json`, `s3dyeh-config.json`, `manifest.json`). El checkpoint V6 se obtuvo mediante fine-tuning iterativo sobre un conjunto local reducido: 84 tablas de entrenamiento, 20 de validación y 11 de test reservadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Table Transformer (detección de objetos basada en transformer, derivada de DETR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | exportación ONNX; no se detallan niveles de cuantización |
| Idiomas soportados | árabe, inglés |
| Licencia | MIT |
| Formato de pesos | ONNX (`table_visual.onnx`) más ficheros JSON de configuración |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Table Transformer de Microsoft, un detector de objetos tipo DETR adaptado a la detección de elementos estructurales de tablas sobre imágenes de página. La entrada es una imagen RGB con redimensionado que preserva el aspecto y tensores de píxel normalizados; la salida son logits de detección y cajas delimitadoras normalizadas. Las etiquetas detectadas son región de tabla, fila, columna, cabecera de columna, cabecera de fila proyectada y celda con spanning.

El checkpoint V6 se deriva mediante fine-tuning iterativo de `microsoft/table-transformer-structure-recognition-v1.1-all` (revisión `7587a7ef111d9dcbf8ac695f1376ab7014340a0c`). El conjunto local de V6 contiene 84 tablas de entrenamiento, 20 de validación y 11 de test reservadas, con tablas sintéticas y geometría de tabla anotada o verificada a partir de publicaciones estadísticas. No se publican los PDF de origen ni los registros de entrenamiento. El post-procesado y la reconstrucción de la tabla se implementan en la librería S3DYEH, no en el propio grafo ONNX.

## Capacidades

- Detección de regiones de tabla en imágenes de página de documentos.
- Detección de filas, columnas y cabeceras de columna.
- Detección de cabeceras de fila proyectadas.
- Detección de celdas con spanning (celdas combinadas).
- Salida de logits de detección y cajas delimitadoras normalizadas para post-procesado.
- Integración con texto nativo de PDF y geometría del documento mediante la librería S3DYEH para reconstruir la tabla.
- Soporte de documentos en árabe e inglés.
- Inferencia en CPU mediante el grafo ONNX.
- No es un modelo de lenguaje: no genera texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Extracción de tablas en informes estadísticos: el modelo detecta filas, columnas y cabeceras sobre la imagen de página y S3DYEH combina esas detecciones con el texto nativo del PDF para reconstruir la tabla en Markdown, lo que resulta adecuado para publicaciones con tablas numéricas.
- Digitalización de documentos en árabe: el modelo está entrenado para documentos en árabe e inglés, por lo que puede usarse en pipelines de extracción de tablas de PDF en árabe con texto nativo.
- Parsing documental en servidores sin GPU: al ser un ONNX pequeño (repo de 0,1 GB) con inferencia en CPU, encaja en entornos de procesamiento por lotes donde no hay acelerador disponible.
- Preprocesado para RAG sobre documentos financieros o administrativos: la reconstrucción de tablas en Markdown permite indexar contenido tabular que de otro modo se perdería en la extracción de texto plano.
- Validación de geometría de tablas: las cajas delimitadoras normalizadas de filas y columnas pueden usarse para comprobar la consistencia de la estructura detectada frente al texto del PDF.
- Integración en la librería S3DYEH: el flujo documentado (`parse` con `s3dyeh-config.json` y `tier="basic"`) permite obtener una salida Markdown del documento con las tablas reconstruidas.

## Benchmarks y rendimiento

| Metrica | Validacion (20 tablas) | Test (11 tablas) |
|---|---:|---:|
| Macro structure F1 a IoU 0.50 | 0.7173 | 0.9148 |
| Exact grid | 16/20 | 5/11 |

La evaluación es local y solo del modelo, sobre conjuntos muy pequeños. La exportación ONNX reprodujo las métricas de test medidas del modelo de origen. No se han publicado resultados de benchmarks estándar (por ejemplo PubTabNet o FinTabNet) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,1 GB y la inferencia puede ejecutarse en CPU según la model card.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeño, cualquier GPU con soporte ONNX Runtime es suficiente, aunque no hay datos de rendimiento por GPU.
- GPU de consumo: previsiblemente cabe en cualquier GPU de consumo, pero no se aportan medidas concretas.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) a través de la librería S3DYEH; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s3dyeh/table-structure-v6 | no disponible | no aplica (visión) | F1 0.9148 en test local (11 tablas) | MIT | Hugging Face, ONNX |
| microsoft/table-transformer-structure-recognition-v1.1-all | no disponible | no aplica (visión) | no disponible en esta ficha | MIT | Hugging Face |
| microsoft/table-transformer-detection | no disponible | no aplica (visión) | no disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita al modelo base y al detector de tablas de Microsoft, ambos de la misma familia. No se dispone de datos de benchmarks comparables para otros modelos de reconocimiento de estructura de tablas en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación es muy pequeño (20 tablas de validación y 11 de test), por lo que las métricas tienen alta varianza y no son representativas de un uso general.
- El reconocimiento visual de estructura puede fallar en celdas combinadas complejas.
- La extracción fiable requiere evidencia del PDF nativo, especialmente para valores numéricos y cabeceras multinivel; el modelo por sí solo no garantiza una reconstrucción correcta.
- Solo se declaran soporte para árabe e inglés; no hay datos sobre otros idiomas.
- No se publican los PDF de origen ni los registros de entrenamiento, lo que limita la reproducibilidad y la auditoría del dataset.
- El post-procesado depende de la librería S3DYEH; el grafo ONNX por sí solo no reconstruye tablas.
- Las funciones adicionales de layout y OCR requieren activos de modelo configurados por separado.
- Licencia MIT con aviso de copyright upstream de Microsoft Table Transformer; conviene revisar el fichero LICENSE incluido antes de uso comercial.
- No es un modelo de lenguaje: no debe evaluarse ni usarse para generación de texto, razonamiento o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/s3dyeh/table-structure-v6
- Modelo base: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- Repositorio Microsoft Table Transformer: https://github.com/microsoft/table-transformer
- Librería S3DYEH: https://github.com/s3dyeh/PDF
- Paper (Smock et al.): https://arxiv.org/abs/2303.00716
