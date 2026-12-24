# ruisv/rcdl-pp-doc

## Resumen

`ruisv/rcdl-pp-doc` es un paquete de tres modelos de vision para analisis de documentos, compilados especificamente para la NPU de los SoC Rockchip RK3588 y RK3588S. Lo publica el autor `ruisv` dentro del ecosistema RCDL, una biblioteca en C++17 y Python que controla directamente la NPU, el RGA y la VPU de estas placas como un pipeline sin copias de memoria. El repo no contiene pesos en safetensors ni GGUF, sino ficheros `.rnpu` en fp16 generados por el compilador de NPU de RCDL y ejecutados por su propio runtime, sin pasar por `librknnrt` ni `rknn-toolkit2`.

Los tres modelos provienen de PaddleOCR: `PP-DocLayout_plus-L` (RT-DETR-L a 800 px, 20 clases de layout, 300 queries), `PP-DocLayout-S` (PicoDet-S a 480 px, 23 clases, con NMS en CPU) y `PP-LCNet_x1_0_doc_ori` (clasificador de orientacion de pagina en cuatro clases, 224 px). El interes practico esta en que eliminan todo el proceso de exportacion a ONNX y conversion a RKNN: se descargan y se cargan directamente en la placa, con una fidelidad respecto a los modelos en coma flotante medida en F1 de 1.000 para el modelo grande y 0.992 para el pequeno.

El caso de uso es el procesamiento OCR en el borde: deteccion de bloques de texto, titulos, tablas, imagenes, formulas y sellos, mas correccion previa de la orientacion de la pagina, todo con licencia Apache-2.0 y redistribuible comercialmente. El repo ocupa 0.1 GB en total, y los modelos miden 94.3 MB, 2.8 MB y 3.4 MB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos independientes: RT-DETR-L (deteccion de layout, 800 px), PicoDet-S (deteccion rapida, 480 px) y PP-LCNet_x1_0 (clasificacion de orientacion, 224 px) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 (compilacion `.rnpu`); normalizacion de entrada uint8 RGB integrada en el build |
| Idiomas soportados | No disponible (modelos de vision; las clases son etiquetas de layout) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rnpu` (propietario de RCDL, compilado por su NPU compiler); no hay build `.rknn` ni ONNX en el repo |

Detalle de ficheros del repo:

| Fichero | Funcion | Entrada | Tamano |
|---|---|---|---|
| `pp_doclayout_plus_l_800_fp16.rnpu` | Layout, 20 clases, 300 queries, sin NMS | 800x800 RGB, estirada | 94.3 MB |
| `pp_doclayout_s_480_fp16.rnpu` | Layout rapido, 23 clases, NMS en CPU | 480x480 RGB, estirada | 2.8 MB |
| `pp_lcnet_doc_ori_224_fp16.rnpu` | Orientacion de pagina: 0, 90, 180 o 270 grados | 224x224 RGB, recorte central | 3.4 MB |
| `pp_doclayout_plus_l_labels.txt` | Nombres de las 20 clases de PP-DocLayout_plus-L, en orden de indice | — | 186 B |
| `pp_doclayout_s_labels.txt` | Nombres de las 23 clases de PP-DocLayout-S, en orden de indice | — | 218 B |

Las dos listas de etiquetas no son identicas: PP-DocLayout-S anade `table_title`, `chart_title`, `header_image` y `footer_image`, y carece de `reference_content` respecto a PP-DocLayout_plus-L.

## Arquitectura y entrenamiento

Los tres modelos son modelos de deteccion y clasificacion de vision, no modelos de lenguaje, y por tanto no tienen fases de RLHF ni DPO asociadas a este repositorio. `PP-DocLayout_plus-L` es un RT-DETR-L (transformer de deteccion con queries) a resolucion de entrada 800x800, con 300 queries y 20 clases de layout, exportado a ONNX antes de su post-procesado; de ahi que el runtime aplique el decodificador DETR sin NMS. `PP-DocLayout-S` es un PicoDet-S a 480x480 con 23 clases, exportado con paddle2onnx en opset 16 y con NMS por clase ejecutado en CPU. `PP-LCNet_x1_0_doc_ori` es un clasificador PP-LCNet_x1_0 a 224x224 que devuelve la clase `k` cuando la pagina esta girada `k x 90` grados en sentido horario.

No se indica en la informacion disponible el numero de tokens, el dataset de entrenamiento, la composicion de clases ni los hiperparametros de entrenamiento originales: los pesos proceden del pipeline de PaddleOCR y aqui solo se documenta su compilacion. La innovacion tecnica de este repositorio no esta en el entrenamiento sino en el despliegue: compilacion a fp16 para la NPU del RK3588 mediante el compilador propio de RCDL, con segmentos de NPU y operadores de CPU intercalados, y un runtime que habla directamente con el driver `rknpu` del kernel. La entrada se acepta en uint8 RGB con la normalizacion absorbida en el propio binario, lo que evita preprocesado adicional.

## Capacidades

- Deteccion de layout de documentos con dos niveles de granularidad y coste: 20 clases (parrafos, titulos de documento y de parrafo, texto, resumenes, tablas, imagenes, graficos, formulas y su numeracion, cabeceras, pies, notas al pie, sellos, referencias, numeros, entre otras) y 23 clases en el modelo pequeno.
- Clasificacion de orientacion de pagina en cuatro clases (0, 90, 180 y 270 grados), con probabilidades y puntuacion de confianza por clase.
- Deteccion DETR sin NMS en el modelo plus-L (300 queries, umbral de score en el runtime) y deteccion con NMS por clase en CPU en el modelo S.
- Ejecucion sobre NPU con escalado de un a tres nucleos: el modelo S pasa de 19 ms a 9 ms y el plus-L de 409 ms a 249 ms.
- Preprocesado integrado: redimensionado y normalizacion en el build, con entrada uint8 RGB.
- No dispone de generacion de texto, OCR de caracteres, tool calling, razonamiento multimodal ni capacidades linguisticas: es un componente de vision previo o posterior a un motor OCR como PaddleOCR.

## Casos de uso

- Segmentacion previa de paginas escaneadas en un pipeline OCR: el modelo plus-L devuelve cajas por clase con las que se decide que regiones se envian al reconocedor de texto, que tablas se procesan con un parser de tablas y que formulas se derivan a un motor especifico. Aporta un F1 de 1.000 frente al modelo en coma flotante.
- Normalizacion automatica de lotes escaneados: `pp_lcnet_doc_ori` detecta paginas giradas 90, 180 o 270 grados antes de cualquier otra etapa, con 2.76 ms de inferencia y acierto del 100 % en las 84 paginas giradas de la bateria de pruebas del autor.
- Digitalizacion masiva de expedientes en un dispositivo empotrado: en un RK3588S, con el modelo S a 19.56 ms por pagina y el plus-L a 415.18 ms, se puede elegir entre priorizar el throughput (modelo S) o la precision de clases (modelo plus-L) segun el tipo de documento.
- Clasificacion de documentos en el borde sin conexion: al ser Apache-2.0 redistribuible, se puede embarcar en productos comerciales que procesan documentos localmente sin enviar datos a la nube.
- Control de calidad de digitalizacion: el modelo plus-L puede usarse para comprobar que una pagina contiene los elementos esperados (por ejemplo, cabecera, sellos y pie de firma) y marcar paginas incompletas o mal recortadas.
- Extraccion de estructura de documentos tecnicos y academicos: la deteccion de `formula`, `formula_number`, `figure_title` y referencias permite ordenar el contenido antes de la conversion a Markdown o JSON.
- Indexacion de archivo historico en placas de bajo consumo: el modelo S, con 2.8 MB y 21.6 ms de tarea completa en RK3588S, es adecuado para procesar lotes grandes con memoria limitada.

## Benchmarks y rendimiento

Rendimiento medido por el autor en RK3588S y RK3588 (RCDL 0.3.0, driver NPU 0.9.8, un nucleo NPU, gobernador de CPU `performance`, proceso fijado a los nucleos A76, mediana de nueve ejecuciones tras al menos un segundo de calentamiento):

| Modelo | Inferencia RK3588S | Tarea completa RK3588S | Inferencia RK3588 | Tarea completa RK3588 |
|---|---|---|---|---|
| PP-DocLayout_plus-L | 415.18 ms | 417.4 ms | 408.68 ms | 411.2 ms |
| PP-DocLayout-S | 19.56 ms | 21.6 ms | 19.27 ms | 21.4 ms |
| PP-LCNet doc_ori | 2.76 ms | 3.2 ms | 2.81 ms | 3.2 ms |

Fidelidad frente a los modelos en coma flotante:

| Build | Concordancia con float | Diferencia de score (mediana) | 1 / 3 nucleos, RK3588 |
|---|---|---|---|
| PP-DocLayout_plus-L | F1 1.000 | 0.0001 | 409 / 249 ms |
| PP-DocLayout-S | F1 0.992 | 0.0016 | 19 / 9 ms |
| PP-LCNet doc_ori | top-1 identico en las 84 paginas giradas; probabilidades dentro de 0.0005 | — | 3.2 / 1.3 ms |

Condiciones de la comparacion: los modelos de layout se evaluaron sobre 21 paginas (20 renderizadas y una etiqueta de producto en chino de la muestra OCR de RCDL), y el de orientacion sobre 21 paginas giradas de las cuatro formas (84 imagenes). Las detecciones se emparejan con score 0.5 por clase e IoU 0.5, y en el modelo S ambos lados usaron el mismo umbral y NMS. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, al no tratarse de modelos de texto.

Resultado de ejemplo sobre `doc_page.jpg`: el modelo plus-L detecta 4 `paragraph_title`, 4 `text`, 1 `header`, 1 `image`, 1 `figure_title`, 1 `formula`, 1 `formula_number` y 1 `number`; el modelo S detecta 4 `text`, 3 `paragraph_title`, 1 `header` y 1 `image`; el de orientacion acierta 4 de 4 orientaciones con score 0.93 cada una.

## Requisitos de hardware

- Unico entorno soportado: Rockchip RK3588 o RK3588S con kernel BSP (probado con 6.1.118 en RK3588S y 6.1.141 en RK3588) y driver NPU 0.9.8.
- Memoria: no se indica consumo de VRAM ni de memoria unificada; el repo completo ocupa 0.1 GB y el modelo mayor pesa 94.3 MB, de modo que la huella es minima frente a los 4 a 8 GB tipicos de estas placas.
- No cabe en GPU de consumo ni en NVIDIA: es exclusivo de la NPU Rockchip; no existe build `.rknn` alternativo ni pesos ONNX en este repositorio.
- Despliegue: paquetes conda de RCDL 0.3.1 o superior en linux-aarch64 (`conda create -n rcdl -c https://mirrors.ruis.ai/conda -c conda-forge rcdl`), y carga directa de los `.rnpu` con `rcdl.Engine(...)` y los metodos `detr_detector`, `box_score_detector` y deteccion de orientacion.
- Latencia y throughput: con un nucleo NPU, 19.56 ms de inferencia por pagina en el modelo S y 415.18 ms en el plus-L sobre RK3588S; con tres nucleos en RK3588, 9 ms y 249 ms respectivamente. En modelo S esto permite decenas de paginas por segundo por nucleo si el resto del pipeline no es el cuello de botella.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Entrada | Licencia | Despliegue |
|---|---|---|---|---|---|
| PP-DocLayout_plus-L (RCDL `.rnpu`) | RT-DETR-L, deteccion | 20 | 800x800 | Apache-2.0 | NPU RK3588, 409 ms (1 nucleo) |
| PP-DocLayout-S (RCDL `.rnpu`) | PicoDet-S, deteccion | 23 | 480x480 | Apache-2.0 | NPU RK3588, 19 ms (1 nucleo) |
| PP-LCNet_x1_0_doc_ori (RCDL `.rnpu`) | Clasificador PP-LCNet | 4 orientaciones | 224x224 | Apache-2.0 | NPU RK3588, 3.2 ms |
| PP-DocLayout_plus-L original (PaddlePaddle, ONNX) | RT-DETR-L, deteccion | 20 | 800x800 | Apache-2.0 | CPU/GPU via ONNX Runtime |
| PP-DocLayout-S original (PaddlePaddle) | PicoDet-S, deteccion | 23 | 480x480 | Apache-2.0 | CPU/GPU via paddle2onnx |
| PP-LCNet_x1_0_doc_ori original (PaddlePaddle) | Clasificador PP-LCNet | 4 orientaciones | 224x224 | Apache-2.0 | CPU/GPU via paddle2onnx |

No se han encontrado en la informacion disponible otros modelos de deteccion de layout compilados para NPU Rockchip con los que comparar directamente. Las alternativas de la misma tarea (DocLayNet y similares) no se mencionan en el material proporcionado; no disponible.

## Limitaciones y advertencias

- Exclusivo de hardware Rockchip RK3588/RK3588S: los `.rnpu` no se pueden ejecutar en CPU, GPU NVIDIA ni en NPU de otras generaciones; no hay build `.rknn` ni ONNX en el repositorio.
- Dependencia de RCDL 0.3.1 o superior y de su runtime propio, no de `librknnrt`; el despliegue queda atado al ecosistema y al canal conda del autor.
- Las dos listas de etiquetas no coinciden: PP-DocLayout-S anade `table_title`, `chart_title`, `header_image` y `footer_image`, pero no tiene `reference_content`. Cualquier logica de post-procesado debe tratar las etiquetas por nombre y no por indice fijo.
- El modelo S aplica NMS en CPU, no en NPU: el coste de la tarea completa (21.6 ms frente a 19.56 ms de inferencia) incluye ese post-procesado y conviene vigilarlo bajo carga concurrente.
- No dispone de reconocimiento de texto: etiquetar un bloque como `text` o `table` no extrae el contenido; hace falta un motor OCR posterior.
- Las medidas se han tomado con un gobernador de CPU `performance` y el proceso fijado a los nucleos A76; en perfiles de ahorro de energia la latencia puede degradarse.
- No hay datos publicados de sesgos en los parametros, pero las clases y los datos de entrenamiento provienen de PaddleOCR y las pruebas incluyen documentacion renderizada y una etiqueta de producto en chino: el comportamiento con idiomas o alfabetos no latinos no esta cuantificado.
- En el material del modelo no se indica la precision sobre paginas con elementos poco comunes (sellos no latinos, graficos complejos, formularios manuscritos); no disponible.
- La licencia Apache-2.0 permite uso comercial y redistribucion, siempre que se conserven avisos de licencia y atribucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ruisv/rcdl-pp-doc
- Repositorio de RCDL: https://github.com/ruisv/rcdl
- Documentacion de la NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Benchmarks de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- PaddleOCR (origen de los modelos): https://github.com/PaddlePaddle/PaddleOCR
- Modelo base PP-DocLayout-S: https://huggingface.co/PaddlePaddle/PP-DocLayout-S
- Modelo base PP-DocLayout_plus-L (ONNX): https://huggingface.co/PaddlePaddle/PP-DocLayout_plus-L_onnx
- Modelo base PP-LCNet_x1_0_doc_ori: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori
