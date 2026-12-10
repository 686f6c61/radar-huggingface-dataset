# train-org/table-transformer-structure-recognition-document-layout-fintabnet-c-det

## Resumen

El modelo `table-transformer-structure-recognition-document-layout-fintabnet-c-det` es un ajuste fino de `microsoft/table-transformer-structure-recognition`, un detector de objetos basado en la arquitectura Table Transformer (DETR adaptado a tablas) que identifica la estructura interna de tablas en documentos: filas, columnas, encabezados, celdas y regiones delimitadas. Lo publica el usuario `train-org` mediante un pipeline automatizado de Hugging Face Jobs, y su nombre sugiere un entrenamiento sobre el conjunto FinTabNet orientado a reconocimiento de layout documental.

El modelo resuelve un problema concreto dentro de los pipelines de extracción de información: localizar y clasificar los componentes estructurales de una tabla antes de aplicar OCR o extracción de contenido. Con 28,8 millones de parámetros y un peso de repositorio de 0,1 GB, es un modelo ligero pensado para inferencia sobre imágenes de páginas o recortes de tablas, no para generación de texto.

Es relevante ahora porque la digitalización masiva de documentos financieros y administrativos exige detectar la estructura tabular con precisión antes de alimentar sistemas RAG o de extracción estructurada. No obstante, se trata de un ajuste fino reciente, con cero descargas y una model card generada automáticamente que no documenta el conjunto de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Table Transformer (DETR con backbone ResNet, detección de objetos) |
| Parametros totales | 28.847.819 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/FP16; admite cuantización estándar de PyTorch) |
| Idiomas soportados | no disponible (independiente del idioma; procesa imágenes) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Table Transformer de Microsoft, una adaptación de DETR que combina un backbone convolucional (ResNet) para extraer características visuales con un codificador-decodificador transformer que predice conjuntos de cajas delimitadoras y etiquetas de clase mediante matching bipartito. En esta variante de *structure recognition*, las clases objetivo son los componentes estructurales de la tabla (filas, columnas, encabezados de fila y columna, celdas y regiones de tabla proyectada).

El ajuste fino se realizó con Hugging Face Jobs sobre hardware `a10g-small`, con un batch total de 8 (batch 4 y acumulación de gradiente 2), learning rate 5e-05, scheduler coseno con warmup del 10 %, optimizador AdamW fused y 1000 pasos de entrenamiento (aproximadamente 2 épocas). La model card indica que el conjunto de datos es "unknown dataset", aunque el nombre del modelo apunta a FinTabNet. No se documentan técnicas de RLHF, DPO ni innovaciones de decodificación; el modelo es puramente supervisado para detección.

## Capacidades

- Detección de objetos sobre imágenes de documentos: localiza cajas delimitadoras de componentes estructurales de tablas.
- Reconocimiento de estructura tabular: identifica filas, columnas, encabezados y celdas dentro de una tabla.
- Procesamiento de layout documental: puede emplearse junto a un detector de layout de página para aislar regiones tabulares.
- Independiente del idioma del contenido: al operar sobre píxeles, no depende del texto de la tabla.
- Integración con la librería `transformers` mediante `TableTransformerForObjectDetection` y pipeline de object-detection.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de modo thinking, visión generativa, audio ni capacidades multimodales más allá de la entrada de imagen.

## Casos de uso

- Extracción de tablas en documentos financieros: se detectan las celdas y encabezados de estados de resultados o balances para posteriormente aplicar OCR celda a celda y reconstruir la tabla en formato estructurado (CSV, JSON).
- Digitalización de informes anuales y 10-K: el modelo aísla la estructura de tablas densas típicas de FinTabNet, lo que permite pipelines de conversión masiva a datos tabulares.
- Preprocesado para sistemas RAG sobre PDF: antes de trocear el texto, se detectan las regiones tabulares y se extraen como bloques estructurados, mejorando la calidad de la recuperación.
- Automatización de facturación y contabilidad: localización de filas y columnas en facturas escaneadas para mapear importes, conceptos e impuestos a un esquema contable.
- Validación de calidad documental: comparación de la estructura detectada con una plantilla esperada para marcar páginas con tablas mal digitalizadas o rotadas.
- Investigación en reconocimiento de documentos: modelo ligero y de licencia MIT para experimentar con variantes de Table Transformer y comparar estrategias de ajuste fino.
- Extracción de tablas en publicaciones científicas: detección de la estructura de tablas en artículos para construir bases de datos de resultados experimentales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluación (no especificado en la model card):

| Metrica | Valor |
|---|---|
| Loss (evaluación) | 1.6004 |
| mAP@50-95 | 0.2834 |
| mAP@50 | 0.5597 |
| mAP@75 | 0.2522 |

Evolución durante el entrenamiento:

| Epoch | Step | Validation loss | mAP@50-95 | mAP@50 | mAP@75 |
|---|---|---|---|---|---|
| 0.4 | 200 | 1.9140 | 0.2359 | 0.4922 | 0.2049 |
| 0.8 | 400 | 1.7003 | 0.2713 | 0.5511 | 0.2407 |
| 1.2 | 600 | 1.6539 | 0.2717 | 0.5496 | 0.2418 |
| 1.6 | 800 | 1.5935 | 0.2823 | 0.5602 | 0.2512 |
| 2.0 | 1000 | 1.6004 | 0.2834 | 0.5597 | 0.2522 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 28,8 M de parámetros; menos de 500 MB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA A10G.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `TableTransformerForObjectDetection`, pipeline `object-detection`, exportación a ONNX Runtime, TorchScript o integración en servicios con FastAPI y Triton.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera del orden de decenas de milisegundos por imagen en GPU moderna, aunque no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (fine-tune) | 28,8 M | Detección de estructura de tablas | MIT | no aplica | Hugging Face, 0 descargas |
| microsoft/table-transformer-structure-recognition | ~28,8 M | Detección de estructura de tablas | MIT | no aplica | Hugging Face, ampliamente usado |
| microsoft/table-transformer-detection | ~28,8 M | Detección de regiones de tabla | MIT | no aplica | Hugging Face |
| microsoft/table-transformer-structure-recognition-v1.1-all | ~28,8 M | Detección de estructura (multidominio) | MIT | no aplica | Hugging Face |

La comparación de rendimiento con los modelos base no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el conjunto de datos de entrenamiento ni el conjunto de evaluación, lo que impide reproducir los resultados.
- El nombre sugiere entrenamiento sobre FinTabNet, pero no se confirma; el rendimiento en tablas de otros dominios (facturas, formularios, documentos manuscritos) es incierto.
- mAP@50-95 de 0,2834 y mAP@75 de 0,2522 indican una localización precisa limitada; para aplicaciones que requieran cajas muy ajustadas puede ser insuficiente.
- Riesgo de falsos positivos y negativos en tablas con estructuras irregulares, celdas combinadas o baja resolución.
- No procesa texto: requiere un OCR posterior para extraer el contenido de las celdas detectadas.
- Sin datos sobre sesgos; al ser un modelo visual, puede verse afectado por sesgos de los documentos de entrenamiento (idioma, tipografía, dominio).
- Licencia MIT, que permite uso comercial sin restricciones adicionales, pero sin garantías del autor.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de validación por la comunidad.
- No apto para generación de texto, razonamiento ni tareas de lenguaje; su uso está acotado a detección de objetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/train-org/table-transformer-structure-recognition-document-layout-fintabnet-c-det
- Modelo base: https://huggingface.co/microsoft/table-transformer-structure-recognition
- Paper de Table Transformer (Microsoft): https://arxiv.org/abs/2110.00061
- Repositorio de referencia de Table Transformer: https://github.com/microsoft/table-transformer
- Conjunto FinTabNet (referencia del nombre del modelo): https://developer.ibm.com/exchanges/data/all/fintabnet/
