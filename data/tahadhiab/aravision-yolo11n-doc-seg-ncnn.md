# tahadhiab/aravision-yolo11n-doc-seg-ncnn

## Resumen

AraVision YOLO11n Document Segmentation (NCNN FP16) es un modelo de segmentación de instancias derivado de Ultralytics YOLO11n-seg, ajustado para detectar y segmentar documentos en imágenes (clase única `0: document`) y exportado al formato NCNN en FP16 con entrada fija de 320x320 RGB. Lo publica el desarrollador tahadhiab y forma parte del proyecto AraVision AI, una aplicación de escaneo documental en tiempo real orientada a dispositivos Android y entornos edge.

Resuelve un problema muy concreto —localizar y delimitar la silueta del documento antes de aplicar rectificación de perspectiva o preprocesado OCR— con un modelo de 5,7 MB de pesos binarios (el repositorio completo ocupa unos 0,6 GB) que se ejecuta íntegramente en el dispositivo sin dependencias de servidor ni conectividad. La versión 1.1.0 corrige el problema de cajas delimitadoras holgadas (sim-to-real) detectado en la versión 1.0.0, para lo cual se reentrenó durante 60 épocas sobre un conjunto real de 1.800 imágenes de entrenamiento, 360 de validación y 240 de test.

Su relevancia actual radica en que demuestra que una variante nano de YOLO11, cuantizada a FP16 y convertida a NCNN, alcanza métricas muy altas en segmentación de documentos (mAP50-M de 0,9901 y Mean Quad IoU de 0,9654 sobre el conjunto de test real) con un consumo de recursos compatible con gama media Android. La licencia AGPL-3.0, heredada de Ultralytics YOLO11, condiciona su incorporación en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-seg (detector y segmentador de instancias, CNN de una sola etapa, familia ultralytics) |
| Parametros totales | no disponible (los pesos binarios exportados ocupan 5.741.616 bytes en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada fija de 320x320 RGB |
| Tipos de cuantizacion | FP16 (exportacion NCNN); el repositorio solo distribuye la variante FP16 |
| Idiomas soportados | ar, en (etiquetado declarado; el modelo no procesa texto) |
| Licencia | agpl-3.0 (GNU AGPL v3.0) |
| Formato de pesos | NCNN (`yolo11n_doc_seg.param` y `yolo11n_doc_seg.bin`); tambien se menciona ONNX en los tags |

## Arquitectura y entrenamiento

La arquitectura base es YOLO11n-seg: un backbone y neck convolucionales ligeros con cabeza de detección y cabeza de máscaras de prototipos (`out1` de forma `[32, 80, 80]`), unidas por la salida de detección con coeficientes de máscara (`out0` de forma `[37, 2100]`). El modelo es de clase única (`document`), por lo que 37 corresponde a cuatro coordenadas de caja, una puntuación de confianza y 32 coeficientes de máscara por anclaje, sobre 2.100 candidatos a 320x320. La exportación a NCNN en FP16 reduce el tamaño de los pesos a menos de 6 MB.

El reentrenamiento de la versión 1.1.0 se realizó durante 60 épocas sobre una partición de documentos reales con 1.800 imágenes de entrenamiento, 360 de validación y 240 de test. Las fuentes de datos declaradas son `aginjoseph/document-segmentation-dataset`, `shregar/doc-midv500-id` (documentos de identidad MIDV-500) y el conjunto sintético propio `tahadhiab/aravision-harddoc-synth-2.4k`. No se indica el número total de tokens ni si hubo fases de RLHF o DPO, que en cualquier caso no aplican a este tipo de modelo. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación de instancias de documentos: devuelve máscara binaria por instancia y caja delimitadora, con una clase única `0: document`.
- Entrada fija de 320x320 RGB con normalización y letterboxing; salida en dos tensores (`out0` con cajas, confianza y coeficientes de máscara; `out1` con las máscaras prototipo).
- Ejecución en dispositivo mediante NCNN, pensada para Android y hardware edge con aceleración CPU (y potencialmente GPU/Vulkan según el runtime).
- Recorte y localización de documentos en escenas reales, incluidos documentos de identidad del conjunto MIDV-500 y un conjunto sintético de documentos difíciles (`harddoc`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual.
- No dispone de modo de razonamiento (etiquetas think), visión general, audio ni capacidades multilingües de procesamiento de lenguaje; los idiomas declarados hacen referencia al etiquetado del repositorio.

## Casos de uso

- Escaneo documental en Android en tiempo real: sobre cada fotograma de la cámara se ejecuta el modelo con entrada 320x320 y se usa la máscara resultante para localizar los cuatro vértices del documento antes de aplicar la corrección de perspectiva. Una salida de 37x2100 y máscaras 32x80x80 mantenida en FP16 encaja en el presupuesto de cómputo de un móvil de gama media.
- Digitalización de documentos de identidad (DPI/pasaporte): el modelo se entrenó con el conjunto MIDV-500, de modo que reconoce el contorno de documentos tipo tarjeta con las mismas convenciones de entrada; útil en flujos de alta de usuario (KYC) en los que la captura debe recortarse con precisión antes de enviar la imagen al OCR.
- Pipeline de preprocesado OCR: actúa como primera etapa de un sistema de OCR; su salida (máscara y caja) permite aislar la región del documento y reducir el área que procesa el motor de reconocimiento, con ahorro de cómputo en el dispositivo y menos falsos positivos.
- Captura de documentos en aplicaciones de inventario o logística: la segmentación de un documento sobre fondos heterogéneos permite recortar albaranes o etiquetas antes de subirlos a un backend, manteniendo la inferencia local y reduciendo el tráfico de datos.
- Escaneo sin red en entornos aislados o con requisitos de privacidad: al ejecutarse con NCNN integrado en la app, no requiere envío de imágenes a un servidor, propiedad relevante para documentos que contienen datos personales.
- Control de calidad de captura: la puntuación de confianza de la detección y la forma de la máscara permiten decidir si el documento está completo y bien encuadrado antes de continuar, mostrando avisos al usuario en tiempo real.
- Aplicaciones de archivo y fotografía de documentos en el dispositivo: segmentación de bordes para recortar y rotar expedientes o facturas, integrable con herramientas de OCR/visión existentes en la app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única evaluación disponible son las métricas del modelo recogidas por el autor:

| Split | mAP50-M | mAP50-95-M | mAP50-B | mAP50-95-B | Mean Quad IoU |
|---|---|---|---|---|---|
| Mixed Val (n=360) | 0,9999 | 0,9788 | 0,9999 | 0,9841 | no disponible |
| Real Test (n=240) | 0,9901 | 0,9793 | no disponible | no disponible | 0,9654 |

## Requisitos de hardware

- Inferencia en CPU de dispositivo móvil: el tamaño de pesos (5,7 MB en FP16) permite modelos residentes en memoria con un footprint muy bajo, propio de NCNN en Android.
- GPU: no se especifica hardware; por el formato de entrada fija 320x320 y el tamaño de la red, el modelo cabe en GPU de consumo (RTX 3060/4060 y superiores) y en GPUs integradas mediante el backend correspondiente de NCNN.
- VRAM estimada: el modelo no publica estimaciones; con 5,7 MB de pesos y activaciones de 32x80x80 el requisito de memoria es de decenas de megabytes, pero no hay cifra oficial disponible.
- Opciones de despliegue: NCNN (nativo, librería declarada) y, por los tags, conversión ONNX para runtimes compatibles; también se podría reconvertir a otros backends de la familia YOLO, aunque sólo la exportación NCNN está verificada con checksums en el repositorio.
- Latencia y throughput: no disponibles; no se publican mediciones de FPS ni de tiempo por inferencia en ningún dispositivo.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos alternativos en la información disponible. Las alternativas de la misma categoría (segmentación de documentos en edge) serían las variantes YOLO11-seg estándar de Ultralytics y modelos de detección de documento como los usados en librerías de escaneo móvil, pero no se dispone de datos de rendimiento de esos modelos en esta ficha.

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| AraVision YOLO11n doc-seg NCNN | no disponible (5,7 MB en FP16) | 320x320 RGB | AGPL-3.0 | Hugging Face (este repositorio) |
| ultralytics/yolo11n-seg (base) | no disponible en esta ficha | flexible (por defecto 640) | AGPL-3.0 | Repositorio Ultralytics |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso del modelo como parte de una aplicación distribuida exige cumprir las obligaciones de la AGPL (publicación del código fuente modificado y del software que lo enlaza si se distribuye). Es una restricción importante para productos propietarios; Ultralytics ofrece un acuerdo comercial alternativo que no cubre automáticamente a este modelo.
- Riesgo de alucinación en forma de detecciones falsas: aunque el modelo es de clase única, la confianza en documentos parcialmente presentes, sombras o patrones similares no está documentada; se recomienda umbral de confianza y validación posterior de la geometría del cuadrilátero.
- Sesgos de datos: entrenado con MIDV-500 y un conjunto sintético; puede degradarse con documentos que difieran de esa distribución (monitor, reconocimiento de tarjetas, documentos irregulares o muy inclinados) sin que se publiquen evaluaciones de dominio abiertas.
- Entrada fija de 320x320: documentos pequeños o con texto fino se benefician de una resolución baja; no hay variante de entrada mayor documentada.
- Sin métricas en idiomas ni en dispositivos: los tags `ar, en` no corresponden a capacidades de texto, y no hay mediciones de latencia que permitan garantizar tiempo real en todos los dispositivos.
- Repositorio poco descargado (0 descargas y 2 likes en el momento de la consulta) y con versión reciente (v1.1.0): el soporte comunitario y la validación independiente son limitados.
- Los tags declaran `onnx` pero los artefactos publicados son únicamente `.param` y `.bin` de NCNN; no hay exportación ONNX verificada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/aravision-yolo11n-doc-seg-ncnn
- Repositorio del proyecto AraVision AI: https://github.com/tahadeab-ai/aravision-ai
- Repositorio base Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Dataset `aginjoseph/document-segmentation-dataset`: https://huggingface.co/datasets/aginjoseph/document-segmentation-dataset
- Dataset `shregar/doc-midv500-id`: https://huggingface.co/datasets/shregar/doc-midv500-id
- Dataset `tahadhiab/aravision-harddoc-synth-2.4k`: https://huggingface.co/datasets/tahadhiab/aravision-harddoc-synth-2.4k
- Contacto del autor: tahadeab60@gmail.com
