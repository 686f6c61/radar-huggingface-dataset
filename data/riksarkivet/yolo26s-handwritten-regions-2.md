# Riksarkivet/yolo26s-handwritten-regions-2

## Resumen

Riksarkivet/yolo26s-handwritten-regions-2 es un modelo de segmentacion de instancias basado en YOLO26s, desarrollado por los Archivos Nacionales de Suecia (Riksarkivet) dentro del proyecto Swedish Lion. Su tarea es localizar y delimitar regiones de texto en documentos historicos manuscritos, con una unica clase etiquetada como "textregion". No es un modelo de lenguaje: es un componente de vision por computador pensado para encadenarse dentro de un pipeline de reconocimiento de texto manuscrito (HTR).

El modelo resuelve el primer paso de un flujo HTR en tres etapas: primero segmenta regiones de texto en la pagina, despues segmenta lineas dentro de cada region y finalmente pasa esas lineas a un modelo de transcripcion. Se entrena sobre un corpus anotado de aproximadamente 31 000 paginas (alrededor de 1,7 millones de lineas) de escritura manuscrita historica sueca, compilado por los Archivos Nacionales de Suecia, el Archivo Municipal de Estocolmo, los Archivos Nacionales de Finlandia y Jamtlands lans fornskriftssallskap.

Su relevancia actual radica en que forma parte de una infraestructura abierta (licencia AGPL-3.0) para digitalizacion masiva de fondos historicos, con integracion documentada en el paquete HTRflow y el modelo complementario Swedish Lion Libre. El repositorio ocupa aproximadamente 0,1 GB y el modelo esta publicado en formato de pesos de Ultralytics (.pt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (segmentacion de instancias, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo segmenta regiones, no reconoce texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (Ultralytics PyTorch) |
| Clases | 1: "textregion" |
| Tamano del repositorio | ~0,1 GB |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura YOLO26s en su variante de segmentacion de instancias, implementada en el repositorio Ultralytics. Produce, por cada region detectada, cajas delimitadoras y mascaras de segmentacion asociadas a la clase unica "textregion". Los detalles de configuracion de la red estan en el archivo config.json del repositorio y los hiperparametros de entrenamiento en args.yaml.

El entrenamiento se realizo sobre un conjunto de datos con anotaciones de regiones compilado por varias instituciones archivisticas nordicas: 31 000 paginas y aproximadamente 1,7 millones de lineas de escritura manuscrita historica. No se especifica en la informacion disponible el numero de tokens ni si hubo fases de ajuste adicionales, al no tratarse de un modelo de lenguaje. Los resultados de evaluacion del entrenamiento se publican en el archivo results.csv del repositorio.

## Capacidades

- Segmentacion de instancias de regiones de texto en documentos manuscritos historicos, con una unica clase ("textregion").
- Deteccion de cajas delimitadoras y mascaras por region, accesibles mediante los objetos `boxes` y `masks` de Ultralytics.
- Integracion como primera etapa de un pipeline HTR de tres pasos (regiones, lineas, transcripcion).
- Uso documentado con el paquete HTRflow y el modelo Swedish Lion Libre.
- No realiza reconocimiento de texto (OCR/HTR) ni generacion de texto.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingues en el sentido de un LLM.

## Casos de uso

- Digitalizacion masiva de fondos archivisticos: el modelo localiza las regiones de texto en cada pagina escaneada de un lote de decenas de miles de documentos, permitiendo despues segmentar lineas y transcribir con un modelo HTR.
- Pipeline HTR completo con HTRflow: se encadena este modelo como etapa de segmentacion de regiones, seguido de un segmentador de lineas y de Swedish Lion Libre para la transcripcion, tal como documenta el autor.
- Procesamiento de documentos con multiples columnas o bloques de texto: la segmentacion por instancias delimita cada region de forma independiente, lo que facilita separar columnas, marginalia y notas antes de la transcripcion.
- Extraccion de estructura de pagina para catalogacion: las cajas y mascaras generadas permiten registrar la geometria de las regiones de texto y asociarla a metadatos de la pagina en un sistema de gestion archivistica.
- Preprocesado para busqueda y recuperacion en archivos historicos: al aislar regiones de texto se reduce el ruido de sellos, bordes y elementos decorativos antes de pasar las imagenes a un motor de transcripcion.
- Investigacion en HTR historico: el modelo sirve como linea base reproducible (licencia abierta, pesos publicos) para comparar estrategias de segmentacion de regiones en corpus manuscritos nordicos.
- Automatizacion de flujos de conservacion y acceso: la deteccion de regiones permite generar recortes y miniaturas por bloque de texto para visores web de documentos historicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite al archivo results.csv del repositorio para consultar las metricas de entrenamiento y evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo YOLO en variante "s" y con un repositorio de ~0,1 GB, es previsible que quepa en GPU de consumo, aunque no se confirma con datos del autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: Ultralytics (PyTorch) mediante `YOLO('model.pt')`; integracion en HTRflow. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el propio autor menciona Swedish Lion Libre como modelo complementario dentro del mismo pipeline (transcripcion de lineas), no como alternativa a esta etapa de segmentacion.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red; para uso comercial en productos propietarios conviene revisar el cumplimiento legal antes de integrarlo.
- El modelo solo segmenta regiones de texto; no transcribe ni interpreta el contenido, por lo que requiere etapas adicionales (segmentacion de lineas y HTR) para obtener texto.
- Entrenado con escritura manuscrita historica sueca y nordica: su comportamiento en otros idiomas, alfabetos o tipografias impresas no esta documentado.
- No se publican metricas de precision/recall ni benchmarks en la model card; el rendimiento real debe validarse con results.csv y con datos propios.
- Riesgo de detecciones erroneas en paginas con ruido, sellos, encuadernaciones o layouts atipicos, no cuantificado en la informacion disponible.
- Sesgos derivados del corpus de entrenamiento (instituciones y fondos concretos); no se documentan analisis de sesgo.
- El codigo de ejemplo de la model card menciona "YOLOv9" en un comentario, aunque el modelo es YOLO26s; es una inconsistencia documental a tener en cuenta.
- No se especifican versiones minimas de Ultralytics ni requisitos de entorno para reproducir la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riksarkivet/yolo26s-handwritten-regions-2
- Configuracion del modelo: https://huggingface.co/Riksarkivet/yolo26s-handwritten-regions-2/blob/main/config.json
- Hiperparametros de entrenamiento: https://huggingface.co/Riksarkivet/yolo26s-handwritten-regions-2/blob/main/args.yaml
- Resultados de entrenamiento: https://huggingface.co/Riksarkivet/yolo26s-handwritten-regions-2/blob/main/results.csv
- Ultralytics: https://github.com/ultralytics
