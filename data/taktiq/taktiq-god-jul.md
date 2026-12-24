# TAKTIQ/TAKTIQ-GOD-JUL

## Resumen

TAKTIQ-GOD-JUL es un detector de objetos de una sola clase basado en YOLO11n (2,6 millones de parametros) desarrollado por TAKTIQ Affärskonsult AB (Suecia) dentro de TAKTIQ Labs. El modelo detecta exclusivamente sombreros de Papa Noel (clase `tomteluva`), es decir, la prenda tipica navidena escandinava, en fotografias.

Se trata de un modelo de broma publicado para la Navidad de 2026, entrenado mediante fine-tuning del checkpoint `yolo11n.pt` preentrenado en COCO (Ultralytics 8.4.254). El autor declara explicitamente que no esta disenado para uso serio y desaconseja su uso en produccion. Aun asi, la ficha resulta relevante como ejemplo documentado de un pipeline de deteccion de clases raras sin anotaciones previas: combinacion de busqueda por color, etiquetas de Open Images V7 y propuestas de un modelo abierto de vocabulario (YOLOE), con revision humana de cada propuesta.

El modelo se distribuye en formato PyTorch (`taktiq-god-jul.pt`) y ONNX (entrada 640×640, opset 17), y ocupa 0,0 GB en el repositorio, lo que refleja su tamano minimo (2,6 M de parametros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n, detector one-stage (Ultralytics) |
| Parametros totales | 2,6 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 640×640 en inferencia, 480×480 en entrenamiento) |
| Tipos de cuantizacion | no disponible (no se publican variantes cuantizadas) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` y ONNX (opset 17, entrada `images`, salida `output0`) |
| Clase detectada | `tomteluva` (sombrero de Papa Noel) |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLO11 (finetune) |

## Arquitectura y entrenamiento

YOLO11n es un detector one-stage de la familia Ultralytics YOLO11, con aproximadamente 2,6 millones de parametros. Se inicializa desde el checkpoint COCO `yolo11n.pt` (version 8.4.254 de Ultralytics) y se ajusta para una unica clase nueva.

El conjunto de entrenamiento tiene 1.703 imagenes (1.508 de entrenamiento y 195 de validacion), construidas a partir de fotografias del split de entrenamiento de Open Images V7: 95 fotografias con 128 sombreros de Papa Noel aceptados tras revision (cada una usada completa y como recorte ampliado, 203 imagenes), 500 fotografias de personas con uno de 29 sombreros recortados superpuestos digitalmente, 550 fotografias de personas, sombreros y cascos sin sombrero navideno, y 450 fotografias con tocaduras rojas o blancas (gorras, turbantes, cascos) como contraejemplos duros. Como Open Images no tiene clase para sombreros de Papa Noel, las candidatas se seleccionaron combinando la etiqueta de imagen "Santa claus", la busqueda por color (rojo y blanco sobre cajas de cabeza) y propuestas del modelo abierto YOLOE con el prompt "santa hat"; cada propuesta se acepto, rechazo o enmascaro con rectangulos grises durante la revision humana. Objetos ambiguos (figurillas, dibujos) se taparon con rectangulos grises.

La receta de entrenamiento usa imagenes de 480 px, lote de 32, entrenamiento solo en CPU. Primero se ejecuto una pasada de 5 epochs sobre un subconjunto menor del mismo tipo, y luego 18 epochs sobre el conjunto completo partiendo de la primera pasada. Las fotografias con sombreros reales se listaron dos veces por epoch. El checkpoint final corresponde al epoch con mejor fitness de Ultralytics en la validacion del conjunto de entrenamiento.

## Capacidades

- Deteccion de objetos de una sola clase (`tomteluva`) en imagenes RGB, con cajas delimitadoras que cubren ala, cono y pompon del sombrero.
- Devuelve cajas con coordenadas (formato `xyxy`), puntuacion de confianza y clase.
- Inferencia via Ultralytics (PyTorch) o via ONNX sin dependencia de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues en el sentido de LLM; las etiquetas del repo incluyen sueco e ingles por el contexto del proyecto.
- No dispone de modo vision generativo, audio ni otras modalidades.

## Casos de uso

- Pruebas experimentales de pipeline: el modelo sirve para validar el flujo completo Ultralytics (carga del `.pt`, `predict`, exportacion ONNX y despliegue en runtime ONNX) en un caso controlado.
- Filtrado previo en galerias fotograficas de eventos navidenos: detectar imagenes que contienen sombreros de Papa Noel para clasificarlas o resaltarlas de forma provisional, teniendo en cuenta la tasa de falsos positivos del 6 %.
- Demostracion de fine-tuning de clases raras: reproduce un metodo de seleccion de datos (etiqueta, busqueda por color y YOLOE) aplicable a otras prendas u objetos sin clase propia en datasets publicos.
- Material docente: ejemplo de evaluacion honesta con test set fijado antes del entrenamiento, umbral elegido en validacion y metrica IoU relajada por la ambiguedad de la caja del gorro.
- Prototipos de vision en dispositivos sin GPU: el modelo cabe holgadamente en CPU por su tamano de 2,6 M de parametros, lo que permite probar inferencia en portatiles o Raspberry Pi sin aceleradores dedicados.
- Filtro de seguridad en aplicaciones de personalizacion de fotos navidenas: como primera capa de descarte de imagenes sin sombrero, siempre con revision humana posterior.

## Benchmarks y rendimiento

El autor publica un benchmark propio sobre un test set fijado antes del entrenamiento: 28 fotografias de personas en Navidad con 61 sombreros etiquetados a mano y 782 fotografias sin sombrero (382 duras con tocaduras rojas o blancas y 400 aleatorias). Una deteccion cuenta como acierto con IoU >= 0,3 (y tambien se reporta a 0,5).

| Umbral | Sombreros detectados (IoU >= 0,3) | Sombreros detectados (IoU >= 0,5) | Cajas extra en las 28 fotos navidenas | Falsas alarmas en 382 duras | Falsas alarmas en 400 aleatorias |
|---|---|---|---|---|---|
| 0,10 | 46 de 61 (75 %) | 40 de 61 | 16 | 95 de 382 | 38 de 400 |
| 0,20 | 40 de 61 (66 %) | 36 de 61 | 10 | 56 de 382 | 29 de 400 |
| 0,30 | 39 de 61 (64 %) | 34 de 61 | 5 | 40 de 382 | 17 de 400 |
| 0,35 (elegido) | 38 de 61 (62 %) | 33 de 61 (54 %) | 4 | 32 de 382 (8 %) | 12 de 400 (3 %) |

En el umbral 0,35 el recall es del 62 % (intervalo del 95 %: 50-73 %) y la tasa global de falsas alarmas en fotografias sin sombrero es de 44 de 782 (6 %). No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de deteccion generales (COCO, LVIS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente despreciable (inferior a 1 GB incluso en FP32) dado que el modelo tiene 2,6 M de parametros.
- GPU recomendadas: cualquiera de consumo (RTX 3060, RTX 4060, RTX 4090) sobrada; tambien A100 o H100 por consistencia en despliegues ya existentes, aunque no se aprovecha el hardware.
- Cabe en consumer GPU y en iGPU integradas; el propio autor lo entreno solo en CPU, lo que confirma que la inferencia en CPU es viable.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (exportacion ONNX 640×640 incluida), y conversiones habituales a TensorRT, OpenVINO o CoreML no documentadas en la informacion disponible.
- Latencia y throughput: no disponible (no se publican medidas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAKTIQ-GOD-JUL (YOLO11n fine-tuned) | 2,6 M | Imagen 640×640 | Recall 62 %, FP 6 % en su test propio | AGPL-3.0 | Hugging Face (0 descargas, 1 like) |
| Ultralytics YOLO11n (base COCO) | 2,6 M | Imagen | COCO mAP no detallado aqui; deteccion de 80 clases, ninguna es sombrero navideno | AGPL-3.0 | Repositorio Ultralytics |
| YOLOE (open vocabulary, usado como apoyo) | no disponible | Imagen | Usado con prompt "santa hat" para proponer cajas; no publica métricas en esta fuente | no disponible | no disponible |
| Otros detectores COCO de la misma escala (p. ej. YOLOv8n, YOLOv5n) | 3 a 7 M | Imagen | No comparables directamente; no tienen clase de sombrero navideno | AGPL-3.0 / otras | Repositorios respectivos |

No hay modelos comparables de la misma tarea publicados en la informacion disponible, mas alla de los detectores genericos de vocabulario abierto usados como componente del pipeline.

## Limitaciones y advertencias

- Modelo declaradamente de broma: el autor indica que no esta construido para uso serio y no debe emplearse como tal.
- Recall moderado: detecta 38 de 61 sombreros (62 %) a IoU >= 0,3, por lo que pierde mas de un tercio de los casos.
- Sesgo hacia falsos positivos con tocaduras rojas o blancas: 8 % de falsas alarmas en las fotografias duras frente al 3 % en las aleatorias, lo que sugiere confusion con gorras, turbantes y cascos.
- Dataset pequeno (1.703 imagenes) y entrenado solo en CPU, con un preentrenamiento subyacente en COCO; posibles sesgos de dominio en la distribucion de Open Images V7 (fotografia de redes sociales y stock).
- Clase unica: no detecta personas ni otras prendas navidenas; las cajas incluyen ala, cono y pompon, lo que puede degradar la IoU en sombreros con cola colgante.
- Licencia AGPL-3.0 inherente a YOLO11: cualquier integracion en un servicio en red puede quedar obligada a liberar codigo fuente, lo que limita su uso comercial cerrado.
- Repositorio practicamente sin uso (0 descargas, 1 like) y publicado apenas unos segundos antes de la consulta; no hay evidencia de estabilidad ni soporte.
- No se ofrecen variantes cuantizadas, parametros de despliegue ni metricas de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TAKTIQ/TAKTIQ-GOD-JUL
- Sitio del autor: https://www.taktiqkonsult.se
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
- Ficheros de entrenamiento referenciados en la model card: `data/training_set_files_first_run.json`, `training/args.yaml`, `training/results.csv`, `training/scripts`
- Benchmark: `benchmark/test_labels.json`, `benchmark/results.json`
