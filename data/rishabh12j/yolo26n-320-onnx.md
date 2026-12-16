# Rishabh12j/yolo26n-320-ONNX

## Resumen

YOLO26n-320-ONNX es una exportación a formato ONNX del modelo de detección de objetos YOLO26n de Ultralytics, fijada a una resolución de entrada de 320 x 320 píxeles y preparada para su ejecución en navegador mediante transformers.js sobre CPU (WebAssembly). Lo publica el usuario Rishabh12j y deriva del modelo base Ultralytics/YOLO26, con pesos entrenados sobre COCO para 80 clases.

El modelo resuelve la detección de objetos en entornos sin GPU, manteniendo el mismo contrato de entrada y salida que la versión de onnx-community (fijada a 640), pero reduciendo la resolución para disminuir el coste computacional en inferencia CPU. La salida es NMS-free: la cabeza one-to-one devuelve directamente las 300 anclas con mayor logit de clase, lo que simplifica el postprocesado.

Es relevante porque permite integrar detección de objetos directamente en aplicaciones web del lado del cliente, sin servidor de inferencia, con dos variantes de pesos (fp32 y cuantizada dinámicamente a QUInt8) y una verificación de paridad documentada frente al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector one-stage, cabeza NMS-free one-to-one) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 320 x 320) |
| Tipos de cuantizacion | fp32 y cuantización dinámica QUInt8 (onnxruntime.quantization.quantize_dynamic) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (onnx/model.onnx y onnx/model_quantized.onnx) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una sola etapa de la familia YOLO26 de Ultralytics, exportado con torch.onnx.export (opset 18) a partir de un wrapper sobre el modelo de detección. La cabeza one-to-one decodifica las cajas x1, y1, x2, y2 a formato centro/tamaño normalizado por el tamaño de entrada, y aplica un TopK(300) sobre el logit máximo de clase para recoger ambas salidas (logits y pred_boxes). El contrato de entrada es pixel_values float32 [1, 3, 320, 320] en RGB dividido por 255 y estirado a 320 x 320 sin letterbox; las salidas son logits float32 [1, 300, 80] (puntuaciones antes de sigmoid) y pred_boxes float32 [1, 300, 4] normalizadas por 320.

Los pesos provienen de yolo26n.pt entrenado sobre COCO (80 clases). No se documenta en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si hubo etapas de ajuste adicionales. La innovación técnica destacable es la eliminación de NMS: basta aplicar sigmoid al logit máximo de cada fila y filtrar por umbral. Se documenta una verificación de paridad del wrapper exportado a 640 frente a onnx-community/yolo26n-ONNX (revisión a8dc7e1) sobre 21 imágenes (una de autotest y 20 fotogramas de ARKitScenes) en ONNX Runtime CPU con umbral 0.4: mismas etiquetas en todas las imágenes, 16 detecciones, peor IoU de caja 1.0000 (límite 0.95) y peor diferencia de puntuación 1.7e-06 (límite 0.02). El mismo wrapper se exportó después a 320.

## Capacidades

- Detección de objetos en 80 clases COCO (persona, vehículo, animales, objetos cotidianos, etc.).
- Inferencia en navegador sobre CPU mediante transformers.js y WebAssembly, sin GPU.
- Salida NMS-free con 300 anclas top-k, lo que reduce el postprocesado a un sigmoid y un filtrado por umbral.
- Entrada de tamaño fijo 320 x 320, con menor coste computacional que la variante de 640.
- Dos variantes de precisión: fp32 y cuantizada dinámicamente a QUInt8.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Detección de objetos en aplicaciones web del lado del cliente: el modelo se carga con transformers.js y ejecuta inferencia en WebAssembly sobre CPU, de modo que la imagen del usuario no sale del navegador.
- Privacidad por diseño en cámaras web: procesar fotogramas localmente para detectar personas u objetos sin enviar vídeo a un servidor, usando la variante cuantizada QUInt8 para reducir el peso de descarga.
- Filtrado previo en pipelines de visión: usar las 300 detecciones top-k como etapa de cribado rápido antes de un modelo más pesado de segmentación o reconocimiento.
- Prototipado educativo y demos interactivas: ejemplos en páginas estáticas que muestran cajas y etiquetas sobre una imagen subida por el usuario, sin infraestructura de backend.
- Aplicaciones de inventario o conteo visual en entornos con recursos limitados: contar botellas, cajas u objetos de las clases COCO en imágenes de baja resolución (320 x 320) donde la precisión fina no es crítica.
- Automatización de tareas en dispositivos embebidos o navegadores de gama baja: al fijar la entrada a 320 se reduce el coste frente a la variante de 640, manteniendo el mismo contrato de E/S.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la verificación de paridad descrita en la sección de arquitectura (21 imágenes, umbral 0.4, peor IoU 1.0000 y peor diferencia de puntuación 1.7e-06 frente al modelo de referencia a 640) y las detecciones de ejemplo en la imagen de autotest a 320 con fp32 y umbral 0.4: bottle 0.747, bottle 0.602 y bottle 0.411.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal, ya que está pensado para CPU vía WebAssembly; no se proporcionan cifras de memoria para ejecución en GPU.
- GPU recomendadas: no disponible; el modelo está orientado a CPU en navegador.
- Cabe en consumer GPU: no disponible (no se documenta ejecución con CUDA/TensorRT).
- Opciones de despliegue: transformers.js (navegador, CPU/WebAssembly) y ONNX Runtime (CPU), que es el runtime usado en la verificación de paridad.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rishabh12j/yolo26n-320-ONNX | no disponible | 320 x 320 fija | no aplica | AGPL-3.0 | Hugging Face, transformers.js/ONNX |
| onnx-community/yolo26n-ONNX | no disponible | 640 x 640 fija | no aplica | no disponible en la información | Hugging Face, transformers.js/ONNX |
| Ultralytics/YOLO26 (modelo base) | no disponible | configurable | no aplica | AGPL-3.0 | Ultralytics / Hugging Face |

La diferencia principal frente a onnx-community/yolo26n-ONNX es la resolución de entrada (320 frente a 640) y, por tanto, el coste computacional en CPU; el contrato de E/S y el esquema de cuantización QUInt8 son equivalentes.

## Limitaciones y advertencias

- La entrada está fijada a 320 x 320 y se estira sin letterbox, lo que distorsiona la relación de aspecto de las imágenes originales.
- Al reducir la resolución frente a la variante de 640, se espera menor precisión en objetos pequeños; no se aportan métricas mAP que cuantifiquen esa pérdida.
- La licencia AGPL-3.0 es copyleft y afecta a la redistribución y al uso en servicios en red; conviene revisar las obligaciones antes de un uso comercial.
- Es un modelo puramente visual: no tiene capacidades de lenguaje, razonamiento ni tool calling.
- Riesgo de falsos positivos y negativos inherente a un detector de 80 clases COCO; el umbral de confianza debe calibrarse por aplicación (el autor usa 0.4 en sus pruebas).
- No se documentan sesgos específicos ni evaluación por subgrupos; el modelo hereda los sesgos de los datos COCO.
- El repositorio figura con tamaño 0.0 GB y 0 descargas en el momento de la consulta; la disponibilidad de los archivos no está verificada más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Rishabh12j/yolo26n-320-ONNX
- Modelo de referencia: https://huggingface.co/onnx-community/yolo26n-ONNX
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Documentación de YOLO26: https://docs.ultralytics.com/models/yolo26/
