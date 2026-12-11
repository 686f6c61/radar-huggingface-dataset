# tinylens/table-structure-detector-base

## Resumen

tinylens/table-structure-detector-base es un modelo de detección de objetos especializado en reconocimiento de estructura de tablas en imágenes de documentos. Desarrollado por tinylens, devuelve cajas delimitadoras para seis clases: la tabla completa, sus filas, sus columnas, los encabezados de columna, los encabezados de fila proyectados y las celdas con spanning. Es funcionalmente equivalente a los modelos de estructura de Microsoft Table Transformer (TATR), pero con una fracción de los parámetros.

El modelo parte de la arquitectura D-FINE small (originalmente entrenada en COCO) y se afina exclusivamente sobre PubTables-1M y PubTables-v2, ambos datasets con licencia CDLA-Permissive-2.0. Con 10.255.041 parámetros y un peso int8 ONNX de 16 MB, está pensado para integrarse en pipelines de extracción de tablas en producción donde el coste computacional y el tamaño del artefacto importan.

Su relevancia actual radica en que supera a TATR v1 y a las variantes v1.1 en los dos conjuntos de evaluación publicados, con menos de la mitad de parámetros y licencia Apache-2.0 (frente a MIT en TATR). La entrada es una imagen de una sola tabla recortada; el modelo no localiza tablas en páginas completas, para lo cual el autor ofrece modelos complementarios de detección de tablas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector de objetos basado en transformer, fine-grained distribution refinement) |
| Parametros totales | 10.255.041 (10.2M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 960x960) |
| Tipos de cuantizacion | fp32 (ONNX, 46 MB), int8 (ONNX cuantizado, 16 MB); pesos safetensors en el repo |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma del texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un D-FINE small, un detector de objetos de tipo transformer con refinamiento de distribución fine-grained, inicializado desde ustc-community/dfine-small-coco y afinado para la tarea de estructura de tablas. La entrada es una imagen RGB normalizada a [0, 1] y redimensionada a 960x960 sin preservar la relación de aspecto. La salida son 300 consultas, cada una con seis puntuaciones sigmoideas (una por clase) y una caja en formato centro-x, centro-y, ancho, alto relativa a la imagen. Una misma consulta puede superar el umbral en más de una clase, lo cual es intencionado (por ejemplo, una fila de encabezado suele ser también una fila).

El entrenamiento se realizó únicamente sobre PubTables-1M y PubTables-v2, ambos con licencia CDLA-Permissive-2.0. PubTables-1M contiene 93.834 tablas en el split de test oficial, procedentes de artículos científicos de PubMed Central; PubTables-v2 contiene 7.680 tablas en test, restringidas a tablas largas o anchas (30 o más filas o 12 o más columnas) y con recorte ajustado. No se menciona en la información disponible el uso de RLHF, DPO ni datos adicionales fuera de estos dos datasets. La innovación principal es la combinación de una arquitectura D-FINE compacta con un régimen de entrenamiento centrado en tablas, que permite superar a TATR con menos parámetros.

## Capacidades

- Detección de la tabla completa como objeto dentro de la imagen recortada.
- Detección de filas de tabla.
- Detección de columnas de tabla.
- Detección de encabezados de columna.
- Detección de encabezados de fila proyectados.
- Detección de celdas con spanning (celdas que ocupan varias filas o columnas).
- Salida de hasta 300 detecciones por imagen con puntuaciones sigmoideas por clase.
- Permite reconstruir la rejilla de celdas intersectando filas y columnas, para su posterior lectura con cualquier motor de OCR.
- Soporte de inferencia en ONNX Runtime (fp32 e int8) y en transformers mediante DFineForObjectDetection sin código remoto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un detector de objetos puro.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Extracción de tablas en pipelines de document AI: dado un recorte de tabla, el modelo devuelve filas y columnas que, intersectadas, generan la rejilla de celdas; cada celda se pasa después a un OCR para obtener el texto. Es adecuado porque su salida estructurada (seis clases) cubre exactamente lo necesario para reconstruir la tabla.
- Procesamiento de literatura científica: PubTables-1M procede de PubMed Central, por lo que el modelo está especialmente ajustado a tablas de artículos académicos con encabezados de columna y filas de cabecera; se usaría para digitalizar tablas de resultados en revisiones sistemáticas.
- Digitalización de tablas largas o anchas: el modelo se evalúa específicamente en PubTables-v2 (tablas de 30 o más filas o 12 o más columnas), lo que lo hace adecuado para informes financieros o anexos con tablas extensas donde TATR v1 falla estrepitosamente (AP medio 38,85 frente a 90,93).
- Despliegue en el navegador o en edge: el ONNX int8 de 16 MB y los 122 ms por imagen en CPU permiten ejecutar la detección en el cliente sin subir documentos a un servidor, como demuestra la demo pública del autor.
- Preprocesado para sistemas RAG sobre documentos: convertir tablas de PDFs en texto estructurado antes de la indexación; el modelo aporta la rejilla y el OCR el contenido, mejorando la calidad de la recuperación frente a extracción de texto plano.
- Automatización de extracción en facturas y albaranes: con un detector de tablas previo (tinylens/table-detector-small o -base) que localice la tabla en la página, este modelo extrae la estructura de la tabla de líneas de detalle para alimentar sistemas de contabilidad.
- Integración en pipelines de CI/CD de datos: al ser Apache-2.0 y tener pesos ONNX ligeros, puede incluirse como paso de validación en la ingesta de documentos, detectando tablas mal formadas o con estructuras inesperadas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. AP estilo COCO (IoU 0.50:0.95, hasta 300 detecciones por imagen) por clase y media de las seis clases, sobre dos conjuntos de test. Tiempo de CPU del modelo int8 ONNX con ONNX Runtime (el propio modelo) o PyTorch (TATR), en la máquina del autor, por lo que es aproximado.

| Modelo | Parametros | Licencia | PubTables-1M test mean AP (AP50) | PubTables-v2 test mean AP (AP50) | CPU ms/imagen |
|---|---|---|---|---|---|
| tinylens/table-structure-detector-small | 3.7M | Apache-2.0 | 90,45 (94,92) | 83,28 (91,41) | 46 |
| tinylens/table-structure-detector-base (este modelo) | 10.2M | Apache-2.0 | 95,58 (97,56) | 90,93 (95,77) | 122 |
| TATR v1 | 28.8M | MIT | 89,74 (96,94) | 38,85 (66,95) | 140 |
| TATR v1.1-all | 28.8M | MIT | 84,09 (96,20) | 78,93 (92,78) | 143 |
| TATR v1.1-pub | 28.8M | MIT | 83,67 (96,07) | 79,58 (92,94) | 143 |
| TATR v1.1-fin | 28.8M | MIT | 58,24 (79,59) | 58,79 (78,50) | 143 |

El desglose de AP por clase en PubTables-1M y PubTables-v2 no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 y del orden de unos cientos de MB en int8; el modelo tiene 10,2M parámetros y la entrada es de 960x960.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona en RTX 4090, A100, H100 y también en GPUs integradas o en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3050, etc.) y en CPU: el autor reporta 122 ms por imagen en CPU con el ONNX int8.
- Opciones de despliegue: ONNX Runtime (recomendado para el modelo int8), transformers con DFineForObjectDetection, y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 122 ms/imagen en CPU para el int8 ONNX según el autor; en GPU la latencia será notablemente menor, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento (mean AP PubTables-1M / v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/table-structure-detector-base | 10.2M | imagen 960x960 | 95,58 / 90,93 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| tinylens/table-structure-detector-small | 3.7M | imagen 960x960 | 90,45 / 83,28 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| microsoft/table-transformer-structure-recognition (TATR v1) | 28.8M | imagen, lado mayor 1000 px | 89,74 / 38,85 | MIT | Hugging Face |
| microsoft/table-transformer-structure-recognition-v1.1-all | 28.8M | imagen, lado mayor 1000 px | 84,09 / 78,93 | MIT | Hugging Face |

El modelo base ofrece el mejor equilibrio entre precisión y tamaño de la comparativa: supera a TATR v1 y v1.1-all en ambos conjuntos con un tercio de los parámetros. La variante small es la opción cuando el presupuesto computacional es mínimo (46 ms/imagen en CPU). TATR mantiene la ventaja de una licencia MIT, pero su rendimiento en tablas largas o anchas (PubTables-v2) es muy inferior.

## Limitaciones y advertencias

- El modelo no localiza tablas en páginas completas: la entrada debe ser una imagen de una sola tabla recortada con un margen de unos pocos píxeles a un pequeño porcentaje. Para páginas completas hay que usar primero tinylens/table-detector-small o -base.
- Entrenado exclusivamente con tablas de artículos científicos (PubTables-1M y PubTables-v2); puede generalizar peor a tablas de otros dominios (facturas, formularios, hojas de cálculo) no representados en el entrenamiento.
- No se publican datos de sesgos; al ser un detector de objetos, el riesgo de sesgo se refiere a la distribución de estilos de tabla del dataset de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir detecciones espurias o duplicadas: el autor recomienda descartar la caja de menor puntuación en pares con IoU superior a 0,5.
- Una misma consulta puede superar el umbral en varias clases de forma intencionada (una fila de encabezado es también una fila); los consumidores deben gestionar esta multilabelidad.
- El redimensionado a 960x960 no preserva la relación de aspecto, lo que puede distorsionar tablas con proporciones extremas.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia de los datasets de entrenamiento (CDLA-Permissive-2.0) si se redistribuyen datos derivados.
- El modelo no realiza OCR: la lectura del contenido de cada celda requiere un motor externo.
- No hay información sobre idiomas soportados porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/table-structure-detector-base
- Modelo hermano small: https://huggingface.co/tinylens/table-structure-detector-small
- Demo en el navegador: https://huggingface.co/spaces/tinylens/table-structure-detector
- Detector de tablas small: https://huggingface.co/tinylens/table-detector-small
- Detector de tablas base: https://huggingface.co/tinylens/table-detector-base
- Demo del detector de tablas: https://huggingface.co/spaces/tinylens/table-detector
- Modelo base D-FINE small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- TATR v1: https://huggingface.co/microsoft/table-transformer-structure-recognition
- TATR v1.1-all: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- TATR v1.1-pub: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-pub
- TATR v1.1-fin: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-fin
- Dataset PubTables-1M: https://huggingface.co/datasets/bsmock/pubtables-1m
- Dataset PubTables-v2: https://huggingface.co/datasets/kensho/PubTables-v2
