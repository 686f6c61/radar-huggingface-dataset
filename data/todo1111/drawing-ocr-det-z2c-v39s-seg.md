# todo1111/drawing-ocr-det-z2c-v39s-seg

## Resumen

`todo1111/drawing-ocr-det-z2c-v39s-seg` es un modelo de deteccion y segmentacion de instancias publicado por el usuario `todo1111` en Hugging Face, orientado a planos tecnicos y dibujos de tipo CAD generados sinteticamente ("Zero-to-CAD"). Se basa en RF-DETR Seg Large (version 1.12.1 de la libreria rfdetr) y se ha entrenado sobre el conjunto sintetico v39s, compuesto por 1450 planos con disposiciones densas y texto inclinado.

El modelo resuelve un problema concreto de OCR sobre planos: localizar y segmentar elementos de anotacion (cotas, tolerancias, GD&T y similares) y tablas, con dos clases declaradas (`item` y `table`). Cada mascara predicha se convierte en una caja orientada mediante `cv2.minAreaRect`, lo que permite obtener rotacion y angulo, algo critico en textos inclinados y anotaciones giradas que los detectores de cajas alineadas a ejes no capturan bien.

Su relevancia es limitada pero tecnica: el repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta, por lo que debe considerarse un experimento de investigacion reproducible mas que un modelo listo para produccion. La propia model card advierte de que las metricas publicadas provienen unicamente de validacion sintetica y no se incluyen resultados sobre planos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg Large (rfdetr 1.12.1), detector-segmentador transformer de tipo DETR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fijada a resolucion 912 px en el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; el idioma del texto detectado no se declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,1 GB; no se especifica safetensors ni formato de checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de pesos de segmentacion COCO (`rf-detr-seg-l-ft.pth`) y realiza un ajuste fino supervisado sobre 1450 dibujos sinteticos v39s, que incluyen piezas Zero-to-CAD, maquetaciones con alta densidad de elementos y texto inclinado. El entrenamiento se hizo con recortes (tiles) de 896 px y stride 672, a resolucion 912, durante 8 epocas con tamano de lote 2 y acumulacion de gradientes de 8 (lote efectivo 16), tasa de aprendizaje 2e-4. No se documentan fases de RLHF, DPO ni aprendizaje por refuerzo; es un ajuste supervisado puro con anotaciones de mascaras/instancias.

La innovacion practica esta en el postprocesado: cada mascara de instancia se transforma en caja orientada con `cv2.minAreaRect` y se aplica NMS a nivel de pagina, lo que permite detectar texto y anotaciones rotadas con precision angular. El codigo asociado (`det_train_seg.py` para entrenamiento y `det_seg_eval.py` para inferencia por teselas, conversion mascara-caja orientada, NMS de pagina y metricas) no se distribuye como paquete sino como referencia de los scripts citados en la model card.

## Capacidades

- Deteccion y segmentacion de instancias en planos tecnicos con dos clases: `item` (cotas, tolerancias, GD&T, etc.) y `table`.
- Prediccion de cajas orientadas (rotadas), con estimacion de angulo para texto inclinado.
- Inferencia por teselas (tiling 896 px, stride 672) con NMS de pagina, pensada para imagenes de alta resolucion.
- Salida con umbral de confianza configurable (0,3 en la evaluacion publicada).
- Manejo de maquetaciones densas (busy layouts) y de texto sesgado, segun el diseno del dataset.
- No se declaran capacidades de generacion de texto, tool calling, razonamiento multietapa, vision general ni audio: el modelo es exclusivamente detector-segmentador.

## Casos de uso

- Pipeline de revision de planos CAD: detectar y segregar automaticamente bloques de anotacion (cotas, tolerancias) frente a tablas en PDFs rasterizados, usando el tiling y la NMS de pagina para planos grandes; la salida rotada facilita la recuperacion posterior de texto con OCR.
- Preextraccion antes de OCR: usar las cajas orientadas como regiones de interes para motores OCR que exigen recortes previamente enderezados, reduciendo errores en texto inclinado (error medio de angulo de 0,76 grados segun la model card).
- Inventariado de tablas tecnicas: la clase `table` obtiene consigna de cobertura del 100% y IoU rotado >= 0,5 del 100% en la validacion sintetica, lo que permite localizar tablas de piezas o listas de materiales en planos.
- Generacion de conjuntos de datos anotados: usar el modelo como preanotador sobre dibujos nuevos para acelerar el etiquetado manual de cotas y tolerancias antes de entrenar un detector propio.
- Investigacion en deteccion rotada: como punto de partida reproducible (scripts y pesos publicos) para comparar estrategias de mascara-a-caja orientada y NMS de pagina frente a detectores de cajas alineadas.
- Control de densidad de anotaciones: contar e inventariar elementos `item` por region de plano para tareas de auditoria o normalizacion de documentacion tecnica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre validacion sintetica (50 planos, umbral de confianza 0,3, IoU rotado):

| Grupo | n | Cobertura >= 50% del gold | IoU rotado >= 0,5 |
|---|---|---|---|
| axis | 2796 | 99,18% | 96,78% |
| slant | 265 | 99,62% | 93,96% |
| table | 95 | 100% | 100% |

Metricas adicionales comunicadas: precision del 96,24% con IoU rotado 0,5; error medio de angulo en elementos inclinados de 0,76 grados. No se han publicado resultados de benchmarks sobre datos reales; la model card indica explicitamente que los resultados con planos reales no estan incluidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo pesa 0,1 GB, pero no se indica el tamano exacto en parametros ni el consumo en precision fp16).
- GPU recomendadas: no disponible; al ser RF-DETR Seg Large y procesar teselas de 896 px a resolucion 912, se espera que requiera una GPU con varios GB de VRAM, pero no hay dato oficial.
- GPU de consumo: no confirmado. El proceso de tiling permite ejecutar por fragmentos, lo que reduce el pico de memoria frente a procesar la pagina completa, aunque no se publican mediciones.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo). El despliegue previsto es mediante la libreria `rfdetr` 1.12.1 y los scripts `det_seg_eval.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| todo1111/drawing-ocr-det-z2c-v39s-seg | Deteccion/segmentacion de instancias con cajas orientadas en planos tecnicos | no disponible | teselas 896 px, resolucion 912 | Apache 2.0 | Hugging Face (0 descargas) |
| RF-DETR Seg Large (base) | Deteccion/segmentacion de instancias generica | no disponible | no disponible | no disponible | libreria rfdetr |
| Detectores DETR para OCR de documentos | Deteccion de texto | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa numerica con alternativas.

## Limitaciones y advertencias

- Validacion unicamente sintetica: las metricas se obtuvieron sobre 50 planos del propio conjunto v39s; no hay evaluacion en planos reales, por lo que el rendimiento en produccion puede degradarse de forma significativa.
- Sesgos de dominio: el modelo esta entrenado con piezas Zero-to-CAD, maquetaciones densas y texto inclinado; otros estilos de rotulacion, tipografias, idiomas o resoluciones estan fuera del alcance documentado.
- No se declaran idiomas soportados, por lo que la deteccion de anotaciones en idiomas distintos de los datos de entrenamiento no esta garantizada.
- Riesgo de alucinacion de detecciones: como cualquier detector con umbral de confianza (0,3 en la evaluacion), pueden aparecer falsos positivos en regiones densas o con texturas complejas; la NMS de pagina solo mitiga duplicados.
- Calidad de las cajas orientadas dependiente de la mascara: la conversion a caja orientada via `cv2.minAreaRect` es sensible a segmentaciones imperfectas, especialmente en elementos parcialmente solapados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; conviene revisar la licencia del modelo base RF-DETR y de los pesos init (`rf-detr-seg-l-ft.pth`) antes de usarlo en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en la fecha de consulta; no hay evidencia de mantenimiento ni de soporte de la comunidad.
- No se documentan formatos de pesos, cuantizaciones ni integraciones de despliegue estandar, lo que anade trabajo de ingenieria para llevarlo a un pipeline productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/todo1111/drawing-ocr-det-z2c-v39s-seg
- Libreria rfdetr: no disponible en la informacion proporcionada
- Paper de RF-DETR: no disponible en la informacion proporcionada
- Repositorio de codigo (`det_train_seg.py`, `det_seg_eval.py`): no disponible en la informacion proporcionada
