# Riksarkivet/yolo26s-handwritten-lines-within-regions-2

## Resumen

El modelo `Riksarkivet/yolo26s-handwritten-lines-within-regions-2` es un modelo de segmentación de instancias basado en YOLO26s, desarrollado por los Archivos Nacionales de Suecia (Riksarkivet) como parte del proyecto Swedish Lion. Su tarea concreta es segmentar líneas de texto manuscrito histórico dentro de regiones de texto previamente recortadas, actuando como segundo eslabón de un pipeline de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition).

A diferencia de un modelo de OCR o de un detector de texto a página completa, este modelo asume que la entrada es una región de texto ya delimitada y devuelve máscaras y cajas de las líneas individuales que contiene. Está pensado para documentos manuscritos de tipo "running-text" (prosa continua) de archivos históricos suecos, y no funciona correctamente sobre páginas completas sin un paso previo de segmentación de regiones.

El modelo es relevante porque forma parte de una cadena de herramientas abierta (Swedish Lion / HTRflow) orientada a digitalización masiva de fondos archivísticos, con licencia CC BY 4.0 y un conjunto de entrenamiento declarado de 31.000 páginas y aproximadamente 1,7 millones de líneas anotadas procedentes de archivos suecos y finlandeses. El repositorio ocupa 0,1 GB y la versión publicada es la v1.0.0 (28 de septiembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiqueta de idioma no declarada; entrenado con manuscrito histórico sueco) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (la model card muestra carga con Ultralytics `YOLO('path/to/your/model.pt')`, lo que sugiere pesos `.pt`; no se detalla en la información) |

## Arquitectura y entrenamiento

El modelo es una instancia de YOLO26 en su variante "s" (small), configurada para segmentación de instancias con una única clase, `textline`. La model card remite a `config.json` y `args.yaml` del repositorio para los detalles de arquitectura e hiperparámetros de entrenamiento, pero esos ficheros no se han incluido en la información proporcionada, por lo que no se dispone de datos concretos sobre número de capas, canales, resolución de entrada o función de pérdida.

El entrenamiento se realizó sobre un conjunto de datos anotado a nivel de línea de 31.000 páginas (aproximadamente 1,7 millones de líneas) de manuscrito histórico sueco, compilado por los Archivos Nacionales de Suecia, el Archivo de la Ciudad de Estocolmo, los Archivos Nacionales de Finlandia y Jämtlands läns fornskriftssällskap. No se indica en la información disponible si hubo aumento de datos, validación cruzada ni qué partición se usó para evaluación; la model card remite a `results.csv` para los resultados de entrenamiento, que no se han proporcionado.

## Capacidades

- Segmentación de instancias de líneas de texto manuscrito dentro de regiones de texto ya recortadas.
- Detección de una única clase: `textline`.
- Devuelve cajas delimitadoras y máscaras de segmentación por línea (salida estándar de Ultralytics).
- Integración con el paquete HTRflow como paso intermedio de un pipeline HTR completo (regiones -> líneas -> transcripción).
- Diseñado específicamente para documentos de prosa continua manuscrita histórica, no para páginas completas ni para texto impreso.
- No es un modelo de lenguaje: no genera texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento declarado es sobre manuscrito histórico sueco.

## Casos de uso

- Digitalización masiva de fondos archivísticos: el modelo se inserta en un pipeline HTR tras un segmentador de regiones y antes de un modelo de transcripción, permitiendo procesar lotes de miles de páginas de manuscrito histórico de forma automatizada.
- Extracción de líneas para entrenamiento de modelos HTR: al segmentar líneas de forma consistente sobre corpus ya anotados, se pueden generar pares imagen-línea/transcripción para ampliar datasets de reconocimiento de escritura.
- Búsqueda y recuperación documental en archivos históricos: una vez segmentadas las líneas y transcritas, se puede indexar el contenido para búsqueda full-text sobre fondos manuscritos que antes no eran consultables.
- Procesamiento de colecciones de archivos municipales y eclesiásticos: el modelo está entrenado con datos de archivos suecos y finlandeses, por lo que encaja en proyectos de digitalización de registros parroquiales, actas municipales y similares.
- Integración en HTRflow: la model card cita explícitamente Swedish Lion Libre y HTRflow como ejemplo de uso, de modo que el caso de uso canónico es ejecutar el pipeline completo con este modelo como etapa de segmentación de líneas.
- Análisis cuantitativo de documentos históricos: la segmentación por línea permite medir número de líneas por región, densidad de escritura o detectar regiones anómalas (páginas en blanco, tablas, sellos) antes de la transcripción.
- Control de calidad en pipelines de digitalización: comparar las líneas detectadas por el modelo con anotaciones humanas para detectar páginas problemáticas y priorizar revisión manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `results.csv` del repositorio para los resultados de entrenamiento y evaluación, pero ese fichero no se ha incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo, pero no se confirma el tamaño exacto de los pesos.
- GPU recomendadas: no disponible. Por el tamaño del repositorio y la variante "s" de YOLO26, es razonable esperar que funcione en GPUs de consumo tipo RTX 3060/4060 o superiores, pero no hay datos oficiales en la información proporcionada.
- Cabe en consumer GPU: previsiblemente sí, aunque no se confirma en la documentación disponible.
- Opciones de despliegue: Ultralytics (carga con `from ultralytics import YOLO`), y a través del paquete HTRflow para el pipeline completo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, este modelo se sitúa en la categoría de segmentadores de líneas de texto manuscrito para pipelines HTR, donde existen alternativas como los modelos de segmentación de líneas de Transkribus o los segmentadores incluidos en Kraken, pero no se han proporcionado métricas que permitan una comparación rigurosa.

| Modelo | Tipo | Clase | Licencia | Disponibilidad |
|---|---|---|---|---|
| Riksarkivet/yolo26s-handwritten-lines-within-regions-2 | YOLO26s (segmentación de instancias) | textline | CC BY 4.0 | Hugging Face |
| Alternativas de segmentación de líneas HTR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no funciona sobre páginas completas: requiere regiones de texto previamente recortadas. Usarlo directamente sobre una página completa producirá resultados incorrectos.
- Entrenado específicamente para manuscrito histórico sueco de prosa continua; su rendimiento fuera de ese dominio (texto impreso, otras lenguas, documentos con tablas o formularios) no está garantizado.
- No se han publicado métricas de evaluación en la información disponible, por lo que no se puede valorar su precisión real frente a alternativas.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar la fuente y no impone restricciones adicionales conocidas; conviene revisar los términos exactos antes de integrarlo en productos.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de falsos positivos y falsos negativos en la detección de líneas, especialmente en documentos con escritura densa, tachaduras o deterioro.
- La model card menciona que el código de ejemplo carga el modelo como `YOLOv9` en un comentario, lo que parece un error de redacción; conviene verificar la compatibilidad real con la versión de Ultralytics utilizada.
- El modelo tiene muy poca tracción en Hugging Face (30 descargas, 1 like) en el momento de la consulta, lo que limita la evidencia comunitaria sobre su funcionamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Riksarkivet/yolo26s-handwritten-lines-within-regions-2
- Configuración del modelo: https://huggingface.co/Riksarkivet/yolo26s-handwritten-lines-within-regions-2/blob/main/config.json
- Hiperparámetros de entrenamiento: https://huggingface.co/Riksarkivet/yolo26s-handwritten-lines-within-regions-2/blob/main/args.yaml
- Resultados de entrenamiento: https://huggingface.co/Riksarkivet/yolo26s-handwritten-lines-within-regions-2/blob/main/results.csv
- Ultralytics (repositorio): https://github.com/ultralytics
- Swedish Lion Libre (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- HTRflow (referenciado en la model card): no disponible como enlace directo en la información proporcionada
