# set-soft/yolo26-tickets

## Resumen

`set-soft/yolo26-tickets` es un modelo de segmentación de instancias de una sola clase, obtenido por ajuste fino (*fine-tuning*) de Ultralytics YOLO26s-seg, que localiza tickets y recibos de compra en fotografías y devuelve su contorno como polígono. Lo publica el usuario `set-soft` en Hugging Face y está pensado como primera etapa de una cadena de procesamiento documental: detectar el ticket, recortarlo, corregir la perspectiva y, por último, extraer el texto con OCR.

El modelo trabaja con imágenes de 640 px de entrada, una única clase (`receipt`) y pesos en formato `.pt` de Ultralytics. Se entrenó sobre el conjunto ReceiptExtractorIS de Roboflow Universe (7.758 imágenes de entrenamiento, 1.291 de validación y 431 de test tras eliminar algunas etiquetas con bounding boxes en lugar de polígonos) durante 60 épocas con paciencia 15, lote 16, sobre una única NVIDIA RTX 3060 y Ultralytics 8.4.244.

Su relevancia es práctica: resuelve un paso concreto y bien delimitado de los pipelines de digitalización de gastos y facturas, con métricas publicadas sobre el split de test del propio dataset (Mask mAP50 de 0,935 y Mask mAP50-95 de 0,876) y una licencia AGPL-3.0 que condiciona su uso comercial cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s-seg (Ultralytics), red de detección y segmentación de instancias en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 640 px) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de Ultralytics; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (Ultralytics), fichero `yolo26-tickets.pt` |

## Arquitectura y entrenamiento

El modelo parte de `yolo26s-seg.pt`, la variante *small* de segmentación de instancias de la familia YOLO26 de Ultralytics, y se ajusta con la API de segmentación de Ultralytics (`yolo segment train`) con `imgsz=640`, `epochs=60`, `patience=15`, `batch=16`, `workers=4` y `device=0`. No se documenta en la información disponible el número total de parámetros ni detalles internos de la arquitectura (backbone, neck, cabezas de máscara) más allá de la referencia a YOLO26s-seg.

Los datos de entrenamiento proceden del dataset ReceiptExtractorIS de Ilai K en Roboflow Universe (versión 1, licencia CC BY 4.0), con 7.758 imágenes de entrenamiento, 1.295 de validación y 431 de test publicadas originalmente; las imágenes de entrenamiento ya venían aumentadas por el autor del dataset. El ajuste realizado por `set-soft` consistió en eliminar algunas imágenes cuyas etiquetas eran bounding boxes en lugar de polígonos, porque el entrenamiento de segmentación de Ultralytics no admite tipos de etiqueta mezclados, lo que dejó 1.291 imágenes de validación y mantuvo el conjunto de test sin cambios. No se indica en la información disponible si hubo entrenamiento adicional con RLHF, DPO u otras técnicas de alineación, algo que no aplica a un modelo de visión de este tipo.

## Capacidades

- Segmentación de instancias de una sola clase (`receipt`) sobre fotografías: devuelve máscaras y polígonos en coordenadas de píxel de la imagen original cuando se usa `retina_masks=True`.
- Detección de múltiples tickets en una misma imagen: cada ticket presente genera su propia detección.
- Salida compatible con la API de Ultralytics (`model.predict(...)`), con acceso a `res.masks.xy`, `res.boxes.conf` y el resto de campos estándar.
- No realiza OCR ni lectura de texto: el modelo solo localiza y delimita el ticket.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, por su naturaleza de modelo de visión.
- No se documentan capacidades de visión más allá de la segmentación de tickets (no hay clasificación de tipo de documento ni detección de texto).

## Casos de uso

- Digitalización de gastos en aplicaciones móviles: el modelo localiza el ticket en una foto tomada con el teléfono y devuelve su polígono; a partir de ahí se recorta, se corrige la perspectiva y se pasa a OCR para extraer importe, fecha y comercio.
- Automatización de contabilidad y notas de gastos: en un pipeline de subida de facturas, el modelo actúa como filtro y localizador previo, de modo que el OCR solo procesa la región del ticket y no la foto completa, reduciendo errores y coste de cómputo.
- Procesamiento por lotes de archivos de tickets: con `retina_masks=True` y umbral de confianza ajustado (por ejemplo 0,25), se puede procesar un lote de fotos para quedarse con la mejor detección por imagen, útil en digitalizaciones masivas de archivos físicos.
- Preprocesado para sistemas de OCR existentes: integrar el modelo como etapa de detección antes de un motor OCR (Tesseract, PaddleOCR, etc.) para mejorar la tasa de acierto en fotos con fondo complejo o tickets girados, aplicando rotaciones de 0°, 90°, 270° y 180° y eligiendo la orientación con mejor resultado posterior.
- Verificación de calidad en capturas de tickets: usar la máscara devuelta para comprobar que el ticket está completo y no recortado antes de aceptar la imagen en un flujo de reembolso o justificación de gastos.
- Investigación y prototipado en visión por computador: como ejemplo reproducible de ajuste fino de YOLO26s-seg sobre un dataset público de Roboflow, útil para comparar estrategias de segmentación documental o para construir variantes con más clases (facturas, albaranes, etiquetas).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el dataset ReceiptExtractorIS:

| Split | Imagenes | Instancias | Box P | Box R | Box mAP50 | Box mAP50-95 | Mask P | Mask R | Mask mAP50 | Mask mAP50-95 |
|---|---|---|---|---|---|---|---|---|---|---|
| Validación | 1291 | 1788 | 0,979 | 0,891 | 0,950 | 0,901 | 0,980 | 0,893 | 0,940 | 0,891 |
| Test | 431 | 594 | 0,984 | 0,874 | 0,953 | 0,894 | 0,980 | 0,870 | 0,935 | 0,876 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. El autor indica que en pruebas informales con algunas fotos de tickets de supermercado el modelo funcionó bien, pero no se ha medido sobre un conjunto etiquetado de esas características.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de la variante *small* de YOLO26 a 640 px, el modelo es ligero y cabe holgadamente en GPU de consumo, aunque no se publican cifras concretas.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX 3060, por lo que una GPU de gama media de consumo es suficiente tanto para entrenar como para inferir.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 o superiores; no se documentan requisitos mínimos exactos.
- Opciones de despliegue: la librería `ultralytics` es la vía principal (`YOLO(path).predict(...)`); también es posible exportar los pesos a otros formatos soportados por Ultralytics (ONNX, TensorRT, etc.), aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia estructural, el modelo es un ajuste fino de Ultralytics YOLO26s-seg; no se dispone de datos de otros detectores o segmentadores de tickets (por ejemplo, variantes basadas en YOLOv8-seg o en modelos de segmentación de documentos) para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Recall de aproximadamente 0,87–0,89: alrededor de uno de cada ocho tickets etiquetados no se detecta con la confianza por defecto, incluyendo tickets parcialmente visibles o solapados. Bajar `conf` (por ejemplo a 0,25) ayuda si solo se necesita la mejor detección por foto.
- La orientación importa: el modelo puede fallar o devolver solo parte del ticket cuando la foto está rotada; se recomienda probar 0°, 90°, 270° y 180° y quedarse con la orientación cuyo resultado posterior (por ejemplo el OCR) sea mejor.
- Tickets curvados: para tickets con forma de barril, el contorno a partir de cuatro esquinas puede cortar texto en el centro; conviene encerrar el polígono completo de la máscara con un pequeño margen.
- Dominio: las imágenes de entrenamiento mezclan fuentes del dataset y muchas parecen escaneos o fotos limpias; tickets sobre fondos muy similares (papel blanco sobre mesa blanca) o muy arrugados pueden ser más difíciles.
- Una sola clase: una foto con varios tickets devuelve varias detecciones, sin distinción entre tipos de documento.
- Licencia AGPL-3.0: al ser un derivado de pesos de Ultralytics YOLO26, Ultralytics establece que los modelos entrenados con su código son AGPL-3.0 por defecto; el uso en productos cerrados o comerciales exige cumplir la AGPL-3.0 o disponer de una Ultralytics Enterprise License.
- No se documentan sesgos específicos ni tasas de alucinación (no aplica a un modelo de segmentación), pero sí la limitación de dominio y de orientación descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/set-soft/yolo26-tickets
- Documentación de Ultralytics YOLO26: https://docs.ultralytics.com/models/yolo26/
- Dataset ReceiptExtractorIS (Roboflow Universe, v1): https://universe.roboflow.com/ilai-k-pp5lo/receiptextractoris/dataset/1
- Perfil del autor del dataset en Roboflow Universe: https://universe.roboflow.com/ilai-k-pp5lo
- Roboflow Universe: https://universe.roboflow.com/
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/deed.en
- Licencia Enterprise de Ultralytics: https://www.ultralytics.com/license
