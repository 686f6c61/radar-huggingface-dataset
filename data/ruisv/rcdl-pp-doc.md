# ruisv/rcdl-pp-doc

## Resumen

El repositorio `ruisv/rcdl-pp-doc` no contiene un modelo de lenguaje, sino un conjunto de tres modelos de vision para analisis de documentos compilados especificamente para la NPU del SoC Rockchip RK3588 y RK3588S. Los desarrolla el autor `ruisv` como parte de RCDL, una biblioteca en C++17 y Python que gestiona la NPU, la RGA y la VPU de estas placas como un pipeline de copia cero. Los pesos se distribuyen en formato `.rnpu`, builds fp16 generados por el compilador de NPU propio de RCDL, y se ejecutan con su propio runtime, que accede directamente al driver de kernel rknpu sin pasar por librknnrt ni rknn-toolkit2.

Los tres modelos derivan de PaddleOCR: `PP-DocLayout_plus-L` (RT-DETR-L a 800 px, 20 clases de layout, 300 queries, sin NMS), `PP-DocLayout-S` (PicoDet-S a 480 px, 23 clases, NMS en CPU) y `PP-LCNet_x1_0_doc_ori` (orientacion de pagina en cuatro giros de 90 grados). El primero es el corte ONNX publicado antes del post-procesado; los otros dos son exportaciones paddle2onnx (opset 16) de los modelos de inferencia publicados.

La relevancia practica esta en el rendimiento medido sobre hardware de borde: el modelo de layout rapido infiere en unos 19,5 ms en RK3588S y el de orientacion en 2,76 ms, con una concordancia con los modelos float de F1 1.000 (plus-L) y F1 0.992 (S). Esto permite montar pipelines de digitalizacion de documentos (deteccion de layout, orientacion y OCR posterior) en placas de bajo consumo, sin GPU dedicada ni exportacion manual a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos: RT-DETR-L (PP-DocLayout_plus-L), PicoDet-S (PP-DocLayout-S) y PP-LCNet_x1_0 (orientacion de pagina) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 (builds `.rnpu` compilados para NPU) |
| Idiomas soportados | no disponible (el modelo card no declara idiomas; las clases son etiquetas de layout) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rnpu` (formato propio de RCDL para NPU Rockchip); no hay `.rknn` ni ONNX en el repo |

Otros datos del repositorio: tamano total de 0,1 GB, libreria `rcdl`, pipeline `object-detection`, creado y actualizado el 3 de diciembre de 2026, sin descargas ni likes.

Ficheros incluidos:

| Fichero | Contenido | Entrada | Tamano |
|---|---|---|---|
| `pp_doclayout_plus_l_800_fp16.rnpu` | Layout, 20 clases, 300 queries, sin NMS | 800x800 RGB, estirado | 94,3 MB |
| `pp_doclayout_s_480_fp16.rnpu` | Layout rapido, 23 clases, NMS en CPU | 480x480 RGB, estirado | 2,8 MB |
| `pp_lcnet_doc_ori_224_fp16.rnpu` | Orientacion: 0, 90, 180 o 270 grados | 224x224 RGB, recorte central | 3,4 MB |
| `pp_doclayout_plus_l_labels.txt` | 20 nombres de clase en orden de indice | — | 186 B |
| `pp_doclayout_s_labels.txt` | 23 nombres de clase en orden de indice | — | 218 B |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: redistribuye pesos ya publicados por PaddleOCR, recompilados para la NPU. `PP-DocLayout_plus-L` corresponde a un RT-DETR-L con entrada de 800x800, 20 clases de layout y 300 queries, sin supresion de no maximos en el grafo (el corte ONNX publicado antes del post-procesado). `PP-DocLayout-S` es un PicoDet-S con entrada de 480x480, 23 clases y NMS por clase ejecutado en CPU. `PP-LCNet_x1_0_doc_ori` es un clasificador de orientacion de pagina que predice el giro en multiplos de 90 grados. Los tres reciben uint8 RGB y llevan la normalizacion dentro del build.

La innovacion tecnica esta en el proceso de compilacion y ejecucion, no en el entrenamiento. RCDL compila los modelos a fp16 para la NPU del RK3588 y los ejecuta con su propio runtime, que maneja directamente el driver rknpu y combina segmentos de NPU con operadores de CPU intercalados. Las listas de clases provienen de la configuracion publicada de los propios modelos. Los dos conjuntos de etiquetas difieren: `PP-DocLayout-S` anade `table_title`, `chart_title`, `header_image` y `footer_image`, y no tiene `reference_content`. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni el uso de RLHF/DPO, que no aplican a esta categoria de modelos.

## Capacidades

- Deteccion de layout de documentos con 20 clases (PP-DocLayout_plus-L): titulos de parrafo y de documento, texto, resumenes, tablas, imagenes, graficos, formulas y sus numeros, cabeceras, pies, notas al pie, sellos, referencias y mas.
- Deteccion de layout rapida con 23 clases (PP-DocLayout-S), incluyendo las clases adicionales `table_title`, `chart_title`, `header_image` y `footer_image`.
- Clasificacion de orientacion de pagina en cuatro clases (giro de 0, 90, 180 o 270 grados en sentido horario).
- Salida de cajas con clase y score para las dos variantes de layout; la variante plus-L no aplica NMS y la S lo hace por clase en CPU.
- Ejecucion sobre NPU Rockchip RK3588/RK3588S con pipeline de copia cero entre NPU, RGA y VPU.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues declaradas; las etiquetas de clase estan en ingles.

## Casos de uso

- Digitalizacion de documentos escaneados en dispositivos de borde: el pipeline detecta regiones de layout con PP-DocLayout_plus-L (415 ms en RK3588S) y las recorta para enviarlas a un motor OCR posterior, todo en la misma placa.
- Preprocesado de OCR en tiempo real: PP-DocLayout-S infiere en 19,56 ms, lo que permite procesar lotes de paginas o flujos continuos de escaneo sin GPU dedicada.
- Correccion automatica de orientacion: PP-LCNet doc_ori clasifica el giro de la pagina en 2,76 ms, de modo que un escaner o camara puede enderezar cada captura antes del OCR.
- Analisis de estructura de facturas y formularios: la deteccion de tablas, cabeceras y bloques de texto permite segmentar campos y tablas para extraccion estructurada en equipos empotrados.
- Indexacion de archivos documentales en el borde: un dispositivo con RK3588 puede etiquetar regiones (titulos, imagenes, formulas) y almacenar metadatos sin enviar las paginas a la nube.
- Lectura asistida en kioscos o terminales de autoservicio: la combinacion de orientacion y layout permite guiar al usuario sobre donde colocar el documento y validar que la captura es correcta.
- Procesamiento de documentos cientificos o tecnicos: la deteccion de formulas, numeros de formula y referencias facilita el recorte de regiones para su reconocimiento posterior.

## Benchmarks y rendimiento

Rendimiento medido por RCDL 0.3.0 sobre NPU driver 0.9.8, un nucleo NPU, gobernador de CPU `performance` y proceso fijado a los nucleos A76; mediana de nueve ejecuciones tras al menos un segundo de calentamiento. RK3588S con kernel BSP 6.1.118 y RK3588 con 6.1.141.

| Modelo | Inferencia RK3588S | Tarea completa RK3588S | Inferencia RK3588 | Tarea completa RK3588 |
|---|---|---|---|---|
| PP-DocLayout_plus-L | 415,18 ms | 417,4 ms | 408,68 ms | 411,2 ms |
| PP-DocLayout-S | 19,56 ms | 21,6 ms | 19,27 ms | 21,4 ms |
| PP-LCNet doc_ori | 2,76 ms | 3,2 ms | 2,81 ms | 3,2 ms |

La columna de inferencia mide los segmentos de NPU y los operadores de CPU intercalados; la tarea completa anade el redimensionado al tensor de entrada y la decodificacion.

Concordancia con los modelos float (layout sobre 21 paginas; orientacion sobre 21 paginas giradas de cuatro formas):

| Build | Concordancia con float | Diferencia mediana de score | Un nucleo / tres nucleos, RK3588 |
|---|---|---|---|
| PP-DocLayout_plus-L | F1 1.000 | 0,0001 | 409 / 249 ms |
| PP-DocLayout-S | F1 0,992 | 0,0016 | 19 / 9 ms |
| PP-LCNet doc_ori | top-1 identico en las 84 paginas giradas; probabilidades dentro de 0,0005 | — | 3,2 / 1,3 ms |

Las detecciones de layout se emparejan con score 0,5 por clase e IoU 0,5; ambas variantes de PP-DocLayout-S usaron el mismo umbral y NMS. Los tiempos a uno y tres nucleos se tomaron con los gobernadores por defecto de las placas. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a esta categoria de modelo.

## Requisitos de hardware

- SoC objetivo: Rockchip RK3588 o RK3588S con NPU; el runtime accede directamente al driver rknpu (probado con driver 0.9.8).
- Memoria: los pesos ocupan 94,3 MB (plus-L), 2,8 MB (S) y 3,4 MB (doc_ori); el consumo de memoria de activaciones no esta detallado en la informacion disponible.
- No cabe ni se ejecuta en GPU consumer (RTX 4090, etc.) ni en CPU x86: los ficheros `.rnpu` son especificos de la NPU Rockchip.
- Despliegue: RCDL 0.3.1 o superior, instalable via conda en linux-aarch64 desde el canal `mirrors.ruis.ai/conda`; API Python con `rcdl.Engine(...).detr_detector()`, `.box_score_detector()` y las funciones `rcdl.detect_detr` y `rcdl.detect_boxes`.
- No requiere exportacion ONNX, conversion ni rknn-toolkit2; no existe build `.rknn` de estos modelos.
- Latencia: de 2,76 ms (orientacion) a 415 ms (layout plus-L) por pagina en un nucleo NPU; el uso de tres nucleos reduce el layout a 249 ms (plus-L) y 9 ms (S).

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Clases | Licencia | Ejecucion en RK3588 |
|---|---|---|---|---|---|
| PP-DocLayout_plus-L (este repo) | RT-DETR-L | 800x800 | 20 | Apache-2.0 | Si, `.rnpu` fp16, 415 ms |
| PP-DocLayout-S (este repo) | PicoDet-S | 480x480 | 23 | Apache-2.0 | Si, `.rnpu` fp16, 19,56 ms |
| PP-LCNet doc_ori (este repo) | PP-LCNet_x1_0 | 224x224 | 4 (orientacion) | Apache-2.0 | Si, `.rnpu` fp16, 2,76 ms |
| PP-DocLayout_plus-L original (PaddlePaddle) | RT-DETR-L | 800x800 | 20 | Apache-2.0 | No directamente; requiere conversion a RKNN |
| PP-DocLayout-S original (PaddlePaddle) | PicoDet-S | 480x480 | 23 | Apache-2.0 | No directamente; requiere conversion a RKNN |

La comparativa se limita a los modelos upstream de PaddleOCR, ya que la informacion disponible no incluye otras alternativas de layout para NPU Rockchip. No se dispone de datos de rendimiento de los originales en la misma placa para comparar latencias.

## Limitaciones y advertencias

- Solo se ejecutan en NPU Rockchip RK3588/RK3588S mediante el runtime de RCDL; no son portables a otras plataformas sin recompilacion.
- Dependencia del ecosistema RCDL (version 0.3.1 o superior) y de su canal conda; no hay soporte para librknnrt ni rknn-toolkit2.
- Los dos conjuntos de etiquetas de layout no son intercambiables: PP-DocLayout-S anade cuatro clases y carece de `reference_content`.
- PP-DocLayout_plus-L no aplica NMS en el grafo; el consumidor debe gestionar las 300 queries y el post-procesado.
- La normalizacion esta dentro del build y las entradas se estiran a la resolucion fija (800x800 o 480x480), lo que puede degradar la deteccion en paginas con relaciones de aspecto extremas.
- No se declaran idiomas soportados ni se documentan sesgos; el modelo card no proporciona informacion al respecto.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede haber falsos positivos o clases mal asignadas en documentos con layouts atipicos.
- Licencia Apache-2.0 en los tres modelos y en las listas de clases, lo que permite redistribucion y uso comercial; conviene verificar igualmente las condiciones de los modelos upstream de PaddleOCR.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ruisv/rcdl-pp-doc
- Repositorio RCDL en GitHub: https://github.com/ruisv/rcdl
- Documentacion del stack NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Benchmarks de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- PaddleOCR (upstream): https://github.com/PaddlePaddle/PaddleOCR
- Modelo base PP-DocLayout-S: https://huggingface.co/PaddlePaddle/PP-DocLayout-S
- Modelo base PP-DocLayout_plus-L (ONNX): https://huggingface.co/PaddlePaddle/PP-DocLayout_plus-L_onnx
- Modelo base PP-LCNet_x1_0_doc_ori: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori
