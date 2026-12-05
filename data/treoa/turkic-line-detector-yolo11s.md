# treoa/turkic-line-detector-yolo11s

## Resumen

`turkic-line-detector-yolo11s` es un modelo de deteccion de objetos basado en YOLO11s, desarrollado por el usuario treoa en el marco de un proyecto de investigacion de la Universidad Nazarbayev (2026), cuyo objetivo es localizar lineas de texto en fotografias y escaneos de paginas manuscritas e impresas. No transcribe texto: devuelve una caja delimitadora por cada linea detectada, que despues se recorta y se pasa a un lector de lineas dentro del pipeline `treoa/turkic-ocr-page-pipeline`. Cubre nueve lenguas turcicas (kazajo, kirguis, uzbeko, turcomano, turco, azeri, tatar, bashkir y sajá) en escritura cirilica y latina.

El modelo parte de los pesos preentrenados de YOLO11s y se entrena en dos etapas: primero sobre 1.557 fotografias reales de cuadernos escolares rusos y despues sobre esas mismas imagenes mas 3.916 paginas generadas sinteticamente en los diez pares lengua-escritura. El checkpoint publicado corresponde a la epoca 95 de 227, seleccionada por la mejor mAP50-95 sobre 450 paginas de validacion.

Su relevancia practica esta en ser un componente especializado y ligero (9,4 millones de parametros en `best.pt`) para la fase de segmentacion de lineas en pipelines OCR de lenguas turcicas, un nicho con poca cobertura en modelos genericos. La contrapartida es que la mayor parte del entrenamiento usa datos sinteticos y el rendimiento sobre paginas reales cae de forma notable respecto a las generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), deteccion de objetos de una etapa |
| Parametros totales | 9.428.179 (almacenados en media precision en `best.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint `best.pt` en media precision; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | kk, ky, uz, tr, az, tt, ba, tk, sah (nueve lenguas turcicas; escritura cirilica y latina) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (checkpoint Ultralytics, pickle de Python) |

## Arquitectura y entrenamiento

Se trata de una red de deteccion de objetos YOLO11s, una arquitectura convolucional de una sola etapa pensada para inferencia rapida, adaptada aqui a la tarea de deteccion de lineas de texto en lugar de clases genericas. El entrenamiento se hizo en dos etapas con tamano de imagen 1280 y semilla 20261121: la primera desde cero sobre 1.557 fotografias de cuadernos escolares rusos (School Notebooks RU); la segunda continuo sobre esas mismas fotos mas 3.916 paginas del generador de paginas del proyecto, dibujadas en los diez pares lengua-escritura. El checkpoint publicado es la epoca 95 de 227.

Ninguna de las paginas generadas de entrenamiento se dibujo con una fuente de uso personal; el detector de los experimentos principales del informe se habia entrenado con 83 paginas mas que si lo hacian, y estos pesos se reentrenaron sin ellas. No se usaron KOHTD, HKR ni paginas de test para entrenar. No se documenta uso de RLHF/DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Deteccion de lineas de texto en fotografias y escaneos de paginas, tanto manuscritas como impresas.
- Salida de una caja por linea (`[x0, y0, x1, y1]` en pixeles de la imagen de entrada) con puntuacion de confianza; no devuelve texto.
- Cobertura de nueve lenguas turcicas en cirilico y latin: kk, ky, uz, tr, az, tt, ba, tk, sah.
- Procesamiento por lotes mediante `--images` (fichero o carpeta) o `--manifest` (TSV con columnas `id` e `image`), con salida TSV (`id`, `n_lines`, `boxes`, `scores`).
- Inferencia en CPU o GPU (`--device cpu`).
- Configuracion de inferencia: confianza 0.25, NMS IoU 0.6, maximo 300 cajas.
- Integracion con el pipeline de pagina `treoa/turkic-ocr-page-pipeline` para recortar cajas y pasarlas a un lector de lineas.

## Casos de uso

- Digitalizacion de cuadernos escolares y apuntes manuscritos: el modelo localiza cada linea de una fotografia de pagina para que un lector OCR posterior transcriba el contenido, lo que resulta util en proyectos de preservacion documental en lenguas turcicas.
- Procesamiento por lotes de archivos documentales: usando `--manifest` con un TSV de identificadores y rutas, se pueden segmentar cientos de paginas en una sola ejecucion y volcar las cajas a un TSV para su consumo aguas abajo.
- Preprocesado en pipelines OCR multilingues: al soportar cirilico y latin en nueve lenguas, sirve como etapa de segmentacion comun antes de un lector especifico por lengua, evitando mantener detectores separados.
- Indexacion y busqueda de documentos escaneados: las cajas por linea permiten recortar regiones y alimentar un motor de reconocimiento que genere texto indexable, por ejemplo en archivos administrativos o academicos de Asia Central.
- Investigacion en reconocimiento de escritura manuscrita: el modelo y su codigo de entrenamiento (`treoa/turkic-ocr-code`) permiten reproducir el pipeline y evaluar el impacto de la deteccion de lineas en la tasa de error de caracteres de un lector.
- Despliegue en entornos con recursos limitados: con 9,4 millones de parametros y latencia de 0,015 s por pagina en una H100, puede ejecutarse en CPU o en GPU de gama media para tareas de segmentacion en tiempo casi interactivo.
- Extraccion de estructura de pagina para analisis documental: las cajas permiten estimar numero de lineas por pagina y su distribucion vertical, util para control de calidad o clasificacion de documentos.

## Benchmarks y rendimiento

| Conjunto de validacion | Precision (IoU 0.5) | Recall (IoU 0.5) | F1 (IoU 0.5) | F1 (IoU 0.75) |
|---|---|---|---|---|
| 300 paginas generadas | 0.997 | 0.997 | 0.997 | 0.992 |
| 150 paginas School Notebooks RU | 0.788 | 0.759 | 0.773 | 0.618 |

El checkpoint se selecciono sobre estas mismas paginas, por lo que las cifras son algo optimistas. Las lineas de referencia de las fotos de cuaderno se reconstruyeron a partir de cajas de palabras, lo que explica parte de la diferencia. En el seguimiento del informe, estos pesos junto con el lector del proyecto procesaron las 150 fotos de cuaderno con un CER de pagina del 30,9% (sin orden); con cajas de linea perfectas el mismo lector alcanzo el 19,6%. La deteccion por si sola tardo una mediana de 0,015 s por pagina en una H100.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,4 millones de parametros en media precision el checkpoint ocupa unos 19,3 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: H100 (referencia de latencia medida, 0,015 s por pagina); cualquier GPU con soporte CUDA 12.8 segun el entorno fijado en `requirements.txt`.
- Cabe en GPU de consumo: si, dado el tamano del modelo; no se documentan modelos concretos probados.
- Opciones de despliegue: inferencia por linea de comandos con `infer.py` (CPU o GPU); al ser un checkpoint Ultralytics, es compatible con el ecosistema de la libreria `ultralytics`. No se documentan exportaciones a ONNX, TensorRT ni otros formatos.
- Latencia y throughput: mediana de 0,015 s por pagina en una H100 para la deteccion; no se publican cifras de throughput ni latencia en CPU.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con otros detectores de lineas de texto (por ejemplo, variantes de DBNet, EAST o detectores genericos YOLO adaptados a OCR). Los unicos datos comparativos internos son los del propio informe: el detector de los experimentos principales se entreno con 83 paginas adicionales con fuente de uso personal y estos pesos se reentrenaron sin ellas.

| Modelo | Parametros | Contexto | F1 (IoU 0.5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkic-line-detector-yolo11s | 9,4 M | no aplica | 0,773 (cuadernos) / 0,997 (generadas) | AGPL-3.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo devuelve cajas en orden de confianza; el pipeline de pagina las ordena en filas de 15 px (sobre pagina de 1280 px) y luego de izquierda a derecha, lo que falla en paginas multicolumna, paginas rotadas y lineas muy inclinadas.
- El F1 de linea en fotos de cuaderno es 0,77 a IoU 0.5, frente a 0,997 en paginas generadas: existe una brecha grande entre datos sinteticos y reales.
- Salvo los cuadernos rusos, todas las paginas de entrenamiento son generadas; no se uso ninguna pagina real en las nueve lenguas para entrenar, lo que limita la generalizacion a documentos reales de esas lenguas.
- Solo se realizo una ejecucion de entrenamiento y no se puntuaron paginas de test para este detector de forma aislada.
- Las metricas de validacion se calcularon sobre el mismo conjunto usado para elegir el checkpoint, por lo que estan sesgadas al alza.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y omisiones de lineas en paginas con ruido, layouts complejos o caligrafias no representadas.
- Licencia AGPL-3.0 para `best.pt` e `infer.py`: el uso comercial exige cumplir las obligaciones de copyleft de la AGPL, lo que puede condicionar su integracion en productos propietarios. Ultralytics sostiene que los modelos entrenados con su codigo quedan bajo AGPL-3.0.
- `best.pt` es un pickle de Python: debe cargarse solo si se confia en su procedencia.
- No se documentan sesgos demograficos o linguisticos especificos mas alla de la sobrerrepresentacion de datos sinteticos y de cuadernos rusos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/treoa/turkic-line-detector-yolo11s
- Pipeline de pagina: https://huggingface.co/treoa/turkic-ocr-page-pipeline
- Codigo de entrenamiento e inferencia: https://huggingface.co/treoa/turkic-ocr-code
- Ultralytics (libreria y YOLO11): https://github.com/ultralytics/ultralytics
- Informe del proyecto: A Handwriting Recognition Model for Turkic Languages in Latin and Cyrillic Script. Project report, Nazarbayev University, 2026 (no se proporciona URL directa).
