# xiasf/buck-ledger-models

## Resumen

Buck Ledger on-device models es un repositorio de modelos ONNX distribuidos por la aplicación Android Buck Ledger, cuyo propósito es la clasificación offline de fotografías de cámaras de trampeo (trail cameras) para fauna silvestre. El repositorio no contiene un modelo único, sino un conjunto de tres modelos preentrenados de terceros exportados a ONNX y modificados para su uso en dispositivo: MegaDetector v6 (MDV6-mit-yolov9-c, de Microsoft AI for Good), SpeciesNet v4.0.3a (de Google) y YOLOX-s (de Megvii).

El problema que resuelve es el filtrado y la clasificación de grandes volúmenes de imágenes capturadas por cámaras trampa sin necesidad de conexión a red ni de subir datos a la nube, lo que resulta relevante para conservación, investigación de campo y gestión cinegética en entornos con conectividad limitada. El repositorio ocupa aproximadamente 0,2 GB y los pesos se almacenan en fp16 en los casos de SpeciesNet y YOLOX-s.

No se dispone de información sobre arquitectura propia, número de parámetros, longitud de contexto ni idiomas, ya que no se trata de un modelo de lenguaje sino de un paquete de modelos de visión por computador empaquetados para una aplicación concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detección de objetos y clasificación de imágenes: YOLOv9-c (MegaDetector v6), SpeciesNet v4.0.3a y YOLOX-s |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | Pesos almacenados en fp16 en SpeciesNet y YOLOX-s; MegaDetector sin dato de precisión de almacenamiento |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | other (compuesta: MIT para MegaDetector, Apache-2.0 para SpeciesNet y YOLOX-s) |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,2 GB |
| Pipeline | No disponible |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

El repositorio agrupa tres modelos de visión por computador, cada uno en un subdirectorio nombrado con los 12 primeros dígitos hexadecimales de su SHA-256. MegaDetector v6 MDV6-mit-yolov9-c es un detector de objetos basado en YOLOv9-c, desarrollado por Microsoft AI for Good, exportado a ONNX. SpeciesNet v4.0.3a es un clasificador de especies desarrollado por Google en su variante always_crop, con las 2498 clases originales agregadas en 77 grupos de visualización y pesos almacenados en fp16. YOLOX-s es un detector de objetos de Megvii con pesos también almacenados en fp16.

No se dispone de información sobre el número de tokens, la composición de los datasets de entrenamiento, ni sobre procesos de ajuste como RLHF o DPO, que no aplican a este tipo de modelos. Las modificaciones respecto a los originales se limitan a la exportación a ONNX, el almacenamiento en fp16 y, en el caso de SpeciesNet, la agregación de clases en grupos de visualización.

## Capacidades

- Detección de objetos en imágenes de cámaras trampa mediante MegaDetector v6 (YOLOv9-c) y YOLOX-s.
- Clasificación de especies animales en 77 grupos de visualización derivados de 2498 clases originales mediante SpeciesNet v4.0.3a.
- Ejecución completamente offline en dispositivo Android, sin necesidad de conexión a red.
- Procesamiento por lotes de fotografías de cámaras trampa para ordenación y filtrado.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking mode), visión generativa, audio ni otras capacidades propias de modelos multimodales generativos.

## Casos de uso

- Clasificación offline de fotos de cámaras trampa en campo: la aplicación Buck Ledger utiliza MegaDetector v6 para detectar animales en las imágenes y SpeciesNet para asignar una especie o grupo, todo en el dispositivo Android sin conexión, lo que permite trabajar en zonas remotas sin cobertura.
- Filtrado previo de imágenes vacías: MegaDetector v6 y YOLOX-s detectan la presencia o ausencia de fauna, de modo que la aplicación puede descartar automáticamente las capturas sin animales y reducir el volumen de imágenes a revisar.
- Investigación de conservación en áreas protegidas: los investigadores pueden procesar miles de imágenes de cámaras trampa en el propio dispositivo antes de sincronizar únicamente los resultados etiquetados, reduciendo el consumo de datos y el tiempo de revisión manual.
- Gestión cinegética: la aplicación puede ordenar y agrupar capturas por especie o grupo de visualización para que el gestor identifique patrones de presencia de fauna en un coto sin subir las imágenes a servidores externos.
- Auditoría y trazabilidad de imágenes: el repositorio organiza cada archivo bajo el prefijo SHA-256 de su contenido, lo que permite verificar la integridad de los modelos descargados por la aplicación en cada dispositivo.
- Integración en pipelines de visión por computador: los modelos ONNX pueden cargarse con runtimes compatibles (ONNX Runtime, entre otros) para prototipar detección y clasificación de fauna en entornos de escritorio o servidor antes de desplegarlos en la aplicación Android.
- Educación y divulgación: el paquete permite demostrar en talleres o actividades de ciencia ciudadana cómo funcionan la detección de objetos y la clasificación de especies con modelos ligeros en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB en disco y los pesos de SpeciesNet y YOLOX-s se almacenan en fp16, por lo que el consumo en memoria es reducido y apto para dispositivos móviles.
- GPU recomendadas: no disponible. El caso de uso declarado es la ejecución en dispositivo Android, por lo que no se especifican GPU de servidor.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) y el formato ONNX, es razonable esperar ejecución en hardware modesto, aunque no se aportan datos concretos.
- Opciones de despliegue: ONNX Runtime en Android (caso de uso declarado por la aplicación Buck Ledger); otros runtimes compatibles con ONNX no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Buck Ledger on-device models (este repositorio) | Paquete ONNX de detección y clasificación de fauna | No disponible | No aplica | other (MIT + Apache-2.0) | Hugging Face, 0 descargas |
| MegaDetector v6 original (Microsoft AI for Good) | Detector de objetos YOLOv9-c | No disponible | No aplica | MIT | Repositorio de Microsoft AI for Good |
| SpeciesNet v4.0.3a original (Google) | Clasificador de especies | No disponible | No aplica | Apache-2.0 | Repositorio de Google |
| YOLOX-s original (Megvii) | Detector de objetos | No disponible | No aplica | Apache-2.0 | Repositorio de Megvii |

La comparativa se limita a los modelos originales de los que derivan los archivos del repositorio, ya que no se dispone de datos de rendimiento ni de parámetros para realizar una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio no es un modelo único sino un paquete de modelos de terceros modificados; la licencia "other" refleja una combinación de MIT y Apache-2.0, por lo que conviene revisar cada licencia original antes de un uso comercial.
- El autor declara explícitamente "no warranty", sin garantías sobre el funcionamiento de los modelos modificados.
- No se dispone de información sobre sesgos, tasas de alucinación ni precisión en especies concretas.
- SpeciesNet ha agregado las 2498 clases originales en 77 grupos de visualización, lo que reduce la granularidad de la clasificación respecto al modelo original.
- No se especifica la precisión de almacenamiento de MegaDetector v6 en el repositorio, a diferencia de SpeciesNet y YOLOX-s, que se almacenan en fp16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación por parte de la comunidad.
- No se proporcionan idiomas soportados ni pipeline, lo que dificulta la integración automatizada en plataformas que dependen de esos metadatos.
- El uso previsto es la clasificación de imágenes de cámaras trampa en dispositivo Android; no debe asumirse su validez para otras tareas de visión por computador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiasf/buck-ledger-models
- MegaDetector (Microsoft AI for Good): no se proporciona enlace en la información disponible.
- SpeciesNet (Google): no se proporciona enlace en la información disponible.
- YOLOX (Megvii): no se proporciona enlace en la información disponible.
- Aplicación Buck Ledger: no se proporciona enlace en la información disponible.
