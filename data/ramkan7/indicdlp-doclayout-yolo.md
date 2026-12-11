# Ramkan7/indicdlp-doclayout-yolo

## Resumen

IndicDLP DocLayout-YOLO es un checkpoint de deteccion de objetos especializado en analisis de maquetacion de documentos (document layout analysis), desarrollado por el usuario Ramkan7. Se trata de un ajuste fino (fine-tuning) del modelo juliozhao/DocLayout-YOLO-DocSynth300K-pretrain sobre un subconjunto seleccionado del dataset IndicDLP de AI4Bharat. El modelo detecta regiones de pagina como encabezados, parrafos, tablas, figuras y listas, empleando el conjunto de 42 clases de etiquetas del dataset original.

La arquitectura subyacente es YOLOv10m en su variante DocLayout, un detector de objetos de una sola etapa adaptado al dominio de documentos. El ajuste se realizo sobre grupos documentales concretos (leyes y normativas, folletos, formularios, periodicos, manuales, avisos, novelas y temarios) con un tamano de entrada de 1280 px y entrenamiento en precision FP32.

El modelo es relevante para pipelines de digitalizacion y comprension documental que necesiten segmentar paginas antes de tareas de OCR o extraccion de informacion. Conviene senalar que el autor advierte explicitamente de que IndicDLP no incluye una categoria FIR separada y que este checkpoint no debe describirse como entrenado o evaluado especificamente para FIRs. El repositorio es de muy reciente creacion y cuenta con cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10m DocLayout (detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint en `.pt`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | no disponible (no se declara licencia propia; el repositorio upstream es AGPL-3.0) |
| Formato de pesos | `.pt` (checkpoint de entrenamiento DocLayout-YOLO) |
| Tamano del repositorio | 0,2 GB |
| Tamano de entrada | 1280 px |
| Numero de clases | 42 clases de maquetacion de IndicDLP |
| Modelo base | juliozhao/DocLayout-YOLO-DocSynth300K-pretrain |
| Dataset de ajuste | ai4bharat/indicdlp (revision 7f23f6d8569dd6336534dd9700259b9843ecab5e) |

## Arquitectura y entrenamiento

El modelo parte de los pesos preentrenados de DocLayout-YOLO-DocSynth300K, un checkpoint de YOLOv10m adaptado al analisis de maquetacion documental y preentrenado sobre el dataset sintetico DocSynth300K. Sobre esa base se realizo un ajuste fino supervisado con el dataset IndicDLP de AI4Bharat, empleando las 42 clases oficiales de maquetacion con identificadores de categoria convertidos a indexacion base cero. El entrenamiento uso AdamW con una tasa de aprendizaje inicial de 0,0002, batch de 4, tamano de entrada de 1280 px, semilla 42 y precision FP32 (sin AMP). La validacion se ejecuto en cada epoca sobre el split oficial de validacion.

El pipeline de datos transmite las filas seleccionadas del dataset (que esta restringido por acceso) y escribe unicamente las paginas coincidentes. El autor indica que la configuracion preveia un maximo de 150 epocas, pero la exportacion local del run contiene solo las epocas 1 a 23. El checkpoint publicado como `best.pt` corresponde a la epoca 16, seleccionada por fitness de validacion. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un detector de objetos. La innovacion principal es la transferencia del preentrenamiento sintetico de DocSynth300K al dominio de documentos de IndicDLP.

## Capacidades

- Deteccion de regiones de maquetacion en paginas de documentos: encabezados, parrafos, tablas, figuras, listas y otras clases del conjunto de 42 etiquetas de IndicDLP.
- Prediccion de cajas delimitadoras (bounding boxes) con sus categorias de maquetacion correspondientes.
- Procesamiento de tipos documentales como leyes y normativas, folletos, formularios, periodicos, manuales, avisos, novelas y temarios.
- Deteccion de objetos de una etapa con soporte de multiples detecciones por pagina (`max_det` configurable, hasta 1000 en el ejemplo de inferencia).
- No realiza transcripcion de texto, extraccion de campos FIR, identificacion de documentos como FIR ni verificacion de registros legales.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de vision, no de lenguaje).
- No se documentan capacidades multilingues ni procesamiento de texto.

## Casos de uso

- Segmentacion previa a OCR en pipelines de digitalizacion: el modelo propone cajas de regiones (parrafos, tablas, figuras) que un motor OCR posterior puede procesar por zonas, mejorando la precision al aislar cada elemento de la pagina.
- Extraccion estructurada de formularios: al detectar las regiones de un formulario, se pueden dirigir los recortes a un extractor de campos, util en la digitalizacion de formularios administrativos del subconjunto IndicDLP.
- Procesamiento de periodicos y revistas: la deteccion de columnas, titulares y figuras permite reconstruir el orden de lectura y alimentar sistemas de archivo de prensa historica.
- Analisis de manuales y temarios tecnicos: la identificacion de tablas, listas y figuras facilita la conversion de documentacion tecnica a formatos estructurados (Markdown, HTML) conservando la jerarquia visual.
- Catalogacion de folletos y avisos: la clasificacion de regiones ayuda a indexar y organizar grandes volumenes de material promocional o informativo en repositorios documentales.
- Preprocesado en sistemas de comprension documental (document AI): el modelo actua como primera etapa de un pipeline multimodal, entregando la maquetacion a un modelo de lenguaje o de vision-lenguaje que realice la comprension semantica.
- Analisis de novelas y textos literarios digitalizados: la deteccion de parrafos y encabezados permite segmentar el texto por capitulos y secciones antes de su transcripcion.

## Benchmarks y rendimiento

Los resultados de validacion proceden del run de W&B `selected_a6000_gpu16`. El autor indica que el baseline preentrenado sin ajuste no fue evaluado por separado en el split de validacion y que no existe una evaluacion en test held-out en la exportacion disponible.

| Checkpoint de validacion | Epoca | Precision | Recall | mAP50 | mAP75 | mAP50-95 | Macro F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline preentrenado zero-shot | — | — | — | — | — | — | No evaluado |
| Mejor checkpoint ajustado | 16 | 0,6614 | 0,5915 | 0,6170 | 0,4721 | 0,4219 | 0,5877 |
| Ultima validacion registrada | 23 | 0,6792 | 0,6013 | 0,6268 | 0,4719 | 0,4142 | 0,6014 |

Las metricas por clase de validacion estan disponibles en `per_class_validation.csv`, que cubre las 42 clases en cada epoca registrada. El autor no proporciona comparaciones con otros modelos de layout analysis.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se ejecuto en una GPU A6000 (48 GB) con batch 4 e imgsz 1280, lo que sugiere que la inferencia con batch pequeno cabe en GPUs de gama media-alta.
- GPU recomendadas: el ejemplo del autor usa `device="0"` sobre una A6000; YOLOv10m es un modelo relativamente ligero, por lo que es probable que funcione en RTX 3090, RTX 4090 y GPUs con 12-24 GB de VRAM, aunque no se publican cifras concretas.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio (0,2 GB) y la arquitectura YOLOv10m, pero no se confirma con mediciones.
- Opciones de despliegue: paquete `doclayout_yolo` (fork upstream de DocLayout-YOLO) con la API `YOLOv10("best.pt")` y `model.predict(...)`. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicDLP DocLayout-YOLO (este) | no disponible | no aplica | mAP50 0,6170 (ep. 16); mAP50-95 0,4219 | no disponible (upstream AGPL-3.0) | Hugging Face, 0 descargas |
| juliozhao/DocLayout-YOLO-DocSynth300K-pretrain | no disponible | no aplica | no evaluado en este split | no disponible | Hugging Face (modelo base) |
| DocLayout-YOLO (upstream, opendatalab) | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub + Hugging Face |

No se dispone de datos de benchmarks comparables de otros detectores de maquetacion en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- No transcribe texto ni extrae campos FIR; solo predice cajas y categorias de maquetacion.
- El autor advierte que IndicDLP no incluye una categoria FIR separada y que el modelo no debe describirse como entrenado o evaluado especificamente para FIRs.
- La precision puede degradarse con escritura manual, escaneos de baja calidad, alfabetos no representados en el entrenamiento y formatos de pagina distintos a los datos de entrenamiento.
- El baseline preentrenado no fue evaluado en el mismo split, por lo que no se puede cuantificar con exactitud la mejora aportada por el ajuste fino.
- No existe evaluacion en un conjunto de test held-out en la exportacion del run; las metricas son de validacion.
- Solo se exportaron 23 de las 150 epocas configuradas, por lo que el entrenamiento podria no haber convergido completamente.
- La licencia del artefacto no esta declarada; el repositorio upstream es AGPL-3.0, pero el autor senala que ello no establece por si solo derechos de redistribucion sobre los datos de entrenamiento ni el checkpoint base. Revisar los terminos upstream antes de desplegar o redistribuir.
- El dataset IndicDLP esta restringido por acceso; se requiere acceso autorizado para reproducir el entrenamiento.
- El modelo tiene cero descargas y cero likes, sin validacion independiente por parte de la comunidad.
- Riesgo de sesgo hacia los tipos documentales del subconjunto seleccionado (leyes, folletos, formularios, periodicos, manuales, avisos, novelas, temarios), con menor cobertura de otros formatos.
- Revisar las predicciones antes de usarlas en flujos de produccion, tal como recomienda el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ramkan7/indicdlp-doclayout-yolo
- Dataset IndicDLP: https://huggingface.co/datasets/ai4bharat/indicdlp
- Repositorio DocLayout-YOLO (upstream): https://github.com/opendatalab/DocLayout-YOLO
- Modelo base DocLayout-YOLO-DocSynth300K-pretrain: https://huggingface.co/juliozhao/DocLayout-YOLO-DocSynth300K-pretrain
- Run de W&B citado por el autor: https://forge.coreweave.com/wandb/New_103/indicdlp-doclayout/runs/4gqvs90f
