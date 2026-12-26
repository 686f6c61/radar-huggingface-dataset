# the-ones-ai/shelfsense

## Resumen

ShelfSense es una familia de modelos de deteccion de objetos YOLO de pequeno tamano, publicada por el usuario the-ones-ai en Hugging Face, orientada a la gestion de inventario en estanterias de comercio minorista. Los modelos detectan tres clases: productos individuales apilados en estanteria (`object`), huecos vacios o faltas de producto (`Empty-Space`) y espacios parcialmente agotados (`Reduced`).

La familia se construye sobre YOLO11 de Ultralytics (y una variante experimental sobre YOLO26), en versiones de pequeno tamano (sufijo `n`, escala nano), pensadas para inferencia en CPU o GPU de bajo consumo. El repositorio agrupa multiples checkpoints experimentales versionados (E04 a E22) con esquemas de clases unificados, lo que permite comparar recetas de entrenamiento y elegir entre detectar solo productos o detectar tambien huecos.

Su relevancia actual reside en el problema concreto que aborda: la deteccion densa de productos en estanterias con cientos de objetos por imagen, un caso de uso con alta demanda en retail automatizado (reposicion, auditoria de planogramas, control de stock) y para el que los modelos generalistas rinden mal por la densidad y la similitud visual entre productos. El modelo esta entrenado con el conjunto SKU-110K, cuyos terminos restringen el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO (familia YOLO11 y YOLO26 de Ultralytics), escala nano |
| Parametros totales | no disponible (checkpoints de escala `n`; no se publica el conteo exacto en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de Ultralytics; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (checkpoints Ultralytics; cargables con `ultralytics.YOLO`) |

## Arquitectura y entrenamiento

ShelfSense emplea la arquitectura de detector de objetos YOLO de Ultralytics en su escala nano, con backbone, neck y cabeza de deteccion estandar. Todos los checkpoints del repositorio comparten un unico esquema de clases: `0` = `Empty-Space` (hueco vacio o falta de producto), `1` = `Reduced` (lineal parcialmente agotada) y `2` = `object` (producto individual en estanteria). Los modelos se derivan de Ultralytics/YOLO11 y Ultralytics/YOLO26 como modelos base y se ajustan finamente para deteccion densa en estanterias.

El entrenamiento combina imagenes del conjunto SKU-110K con anotaciones humanas de huecos y, en al menos una receta (E06), pseudo-etiquetas generadas entre conjuntos de datos para unificar las tres clases. Las distintas versiones experimentales exploran variantes metodologicas: deteccion independiente de productos y huecos (E04, E07), modelos unificados de tres clases (E06, E20, E22), un candidato orientado a CPU basado en YOLO26 (E09) y un modelo de productos a resolucion 1024 px (E21). La documentacion del repositorio no detalla el numero de imagenes de entrenamiento ni la composicion exacta del dataset ni si se aplico una fase de alineacion con preferencias; esa informacion no esta disponible.

## Capacidades

- Deteccion densa de productos individuales en estanterias, con capacidad de manejar cientos de objetos por imagen (`max_det` configurable hasta 1000 en el ejemplo de la model card).
- Deteccion de huecos vacios (`Empty-Space`) y espacios parcialmente agotados (`Reduced`), segun el checkpoint elegido.
- Modelo de productos independiente (E07, E21) y modelo unificado de productos y huecos (E06, E20, E22).
- Ejecucion a diferentes resoluciones de entrada: 640 px para los modelos de gaps y productos combinados, 1024 px para E21 (mejor calidad de caja de producto a coste aproximado de 2x tiempo de GPU).
- Candidato especifico orientado a CPU con base YOLO26n (E09).
- Inferencia estandar mediante la libreria `ultralytics` (prediccion, exportacion a otros formatos superiormente soportada por Ultralytics; no documentada en la card).
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, tool calling, agentes ni multilingues.

## Casos de uso

- Auditoria de reposicion en tienda: fotografiar la estanteria y ejecutar E20 o E22 para localizar huecos y facings agotados; el aviso de huecos se traduce en ordenes de reposicion al personal de sala.
- Control automatico de planogramas: usar E06 o E20 para contar productos por balda y comparar contra el planograma esperado, detectando desviaciones de facings.
- Analitica de disponibilidad: desplegar el modelo sobre camaras fijas o moviles del lineal para monitorizar la tasa de huecos a lo largo del dia, con los falsos positivos como metrica de calidad operativa (9,7% en E06 y 23,6% en E20 sobre el conjunto de prueba con 72 fotos sin huecos).
- Inspeccion de vitrinas y frigorificos: usar los modelos E06/E20/E22 con la metrica especifica de gaps en coolers (AP50 0,055 en E06 frente a 0,311 en E20), siendo E20 la opcion con mejor cobertura en ese escenario.
- Deteccion de productos a alta resolucion: emplear E21 a `imgsz=1024` en flujos donde la cuenta exacta de productos importa mas que la deteccion de huecos (AP50-95 0,589 en SKU-110K val, el mejor del repositorio).
- Prototipado en CPU: usar E09 (YOLO26n) en entornos sin GPU, como tablets o equipos de tienda, para una primera version de deteccion de huecos.
- Sistemas de inventario autonomas con robots de estanteria: integrar el detector en el pipeline de vision de un robot que recorre lineal, aprovechando la escala nano para bajas latencias en hardware limitado.
- Generacion de datos para modelos mayores: usar los checkpoints de productos como etiquetadores previos (pseudo-labeling) en la propia linea del proyecto.

## Benchmarks y rendimiento

La model card publica resultados sobre SKU-110K val y sobre un conjunto de 401 fotos con etiquetado humano de huecos (incluyendo 72 fotos sin huecos para medir falsos positivos).

Huecos (`Empty-Space`), confianza 0,25:

| Checkpoint | Recall de region | Falsa alarma | Precision de region | Box AP50 | Cooler gaps AP50 |
|---|---:|---:|---:|---:|---:|
| E06 | 0,141 | 9,7% | 0,881 | 0,196 | 0,055 |
| E20 | 0,343 | 23,6% | 0,787 | 0,370 | 0,311 |
| E22 | 0,406 | 33,3% | 0,725 | 0,426 | 0,261 |

Productos (`object`):

| Checkpoint | Fotos de test | AP50 | AP50-95 |
|---|---|---:|---:|
| E06 | SKU-110K val, copias a 640 px | 0,892 | 0,540 |
| E20 | SKU-110K val, copias a 640 px | 0,879 | 0,511 |
| E22 | SKU-110K val, copias a 640 px | 0,880 | 0,511 |
| E07 a 640 | SKU-110K val, fotos originales | 0,899 | 0,549 |
| E21 a 1024 | SKU-110K val, fotos originales | 0,930 | 0,589 |

La model card advierte explicitamente de comparar solo filas con las mismas fotos de test.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; al tratarse de detectores YOLO de escala nano, la huella es pequena (checkpoints de repositorio de 0,0 GB en el total listado por Hugging Face).
- GPU recomendadas: no disponible como recomendacion oficial; cualquier GPU consumer moderna (por ejemplo, RTX 4090) ejecuta los checkpoints con holgura, y el repositorio menciona E09 como candidato orientado a CPU.
- Cabe en GPU consumer: si, al ser modelos de escala `n` de YOLO11/YOLO26.
- Opciones de despliegue: libreria `ultralytics` (Python) via `YOLO(weights).predict(...)`; la card no documenta exportaciones a ONNX, TensorRT ni formatos equivalentes.
- Latencia y throughput estimados: no disponible; la card indica que E21 a 1024 px consume aproximadamente el doble de tiempo de GPU que los modelos a 640 px.
- Ejemplo de inferencia de la card: `imgsz=640`, `conf=0.18`, `max_det=1000`; en el benchmark de huecos se usa `conf=0.25`.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Resolucion de trabajo | AP50 (productos) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| ShelfSense E06 (`production/best.pt`) | YOLO11n | 3 (productos + huecos) | 640 | 0,892 | AGPL-3.0 | Hugging Face |
| ShelfSense E20 | YOLO11n | 3 (productos + huecos) | 640 | 0,879 | AGPL-3.0 | Hugging Face (propuesto reemplazo de E06) |
| ShelfSense E21 | YOLO11n | Solo productos | 1024 | 0,930 | AGPL-3.0 | Hugging Face |
| YOLO11 estandar de Ultralytics | YOLO11n | 80 clases COCO | 640 | no disponible para deteccion densa de SKU-110K | AGPL-3.0 | Ultralytics |
| Modelos especializados para SKU-110K | no disponible | productos | variable | no disponible | segun repositorio | no disponible |

No se dispone en la informacion proporcionada de comparativas con modelos no-YOLO de deteccion abierta (por ejemplo, DETR o RT-DETR) ni de resultados de YOLO26n publicados aparte de la referencia a E09.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso implicado en un servicio de red obliga a cumplir las obligaciones de la licencia AGPL, lo que puede ser restrictivo en entornos comerciales cerrados.
- Restriccion adicional del dataset: los pesos se entrenaron con imagenes de SKU-110K, publicadas para uso academico y no comercial; la propia model card pide comprobar los terminos del dataset antes de cualquier uso comercial.
- Alucinacion de huecos: sobre 72 fotos sin huecos, el modelo produce al menos una falsa alarma en el 9,7% (E06), 23,6% (E20) y 33,3% (E22) de los casos, lo que exige validacion humana o umbrales ajustados en produccion.
- Precision de cajas de hueco baja (Box AP50 entre 0,196 y 0,426): los huecos detectados son aproximados y no deben usarse para metricas exactas de superficie ocupada.
- Rendimiento pobre en huecos dentro de vitrinas frigorificas (AP50 de 0,055 en E06 y 0,311 en E20).
- Solo detecta las tres clases del esquema unificado; no reconoce categorias de producto, marcas ni SKU concretos.
- E21 no detecta huecos, solo productos, y requiere ejecucion a `imgsz=1024` (aprox. 2x coste de GPU frente a 640).
- El modelo E20 se presenta como candidato a reemplazo de E06 pero no ha sido promovido oficialmente a la ruta `production/`.
- Los resultados publicados se limitan al dominio SKU-110K y al conjunto de validacion del repositorio; no hay evaluacion en condiciones de tienda reales.
- No se documenta el numero de parametros, el dataset completo de entrenamiento ni la composicion de las pseudo-etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/the-ones-ai/shelfsense
- Repositorio base del modelo: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics YOLO11: no disponible en la informacion proporcionada
- Dataset SKU-110K: no disponible enlace en la informacion proporcionada
- Model card del autor: incluida en la pagina de Hugging Face del repositorio
