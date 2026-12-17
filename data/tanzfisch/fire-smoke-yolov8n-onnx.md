# tanzfisch/fire-smoke-yolov8n-onnx

## Resumen

`fire-smoke-yolov8n-onnx` es la exportación a formato ONNX del modelo `rabahdev/fire-smoke-yolov8n`, un detector de objetos basado en YOLOv8n (la variante "nano" de Ultralytics) ajustado para detectar humo y fuego en imágenes. El autor de esta réplica, `tanzfisch`, no ha reentrenado ni cuantizado los pesos: se limita a convertir el `best.pt` original a ONNX con `imgsz=640`, `opset=12` y `simplify=False`, manteniendo la salida en tensor `[1, 6, 8400]` sin NMS integrado.

El modelo resuelve una tarea de visión por computador muy concreta —detección de incendios y humo— con un coste computacional muy bajo: 3,0 millones de parámetros y una entrada fija de 640×640 en float32. Su relevancia práctica radica en que puede ejecutarse en CPU mediante OpenCV DNN sin depender de PyTorch, lo que facilita su integración en plataformas autoalojadas como Rückgrat para vigilancia de cámaras en tiempo real.

Al ser una conversión de formato, la ficha describe tanto las características heredadas del modelo base (arquitectura, entrenamiento, métricas) como las particularidades del artefacto ONNX (interfaz de entrada/salida, preprocesado, checksums).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics), red convolucional de detección de objetos |
| Parametros totales | 3,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible; el export es float32 sin cuantización |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 12), entrada `[1, 3, 640, 640]` float32, salida `[1, 6, 8400]` |
| Modelo base | rabahdev/fire-smoke-yolov8n (revisión `13017fe8af477c25f5298d168e2dfede4b000753`) |
| Clases | 0: smoke, 1: fire |
| Tamaño del repositorio | 0,0 GB (según Hugging Face) |
| Fecha de creación | 2026-12-17 |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv8n, la variante más pequeña de la familia YOLOv8 de Ultralytics: un detector de una sola etapa (single-stage) con backbone convolucional, cuello tipo PAN-FPN y cabeza de detección anclada. El modelo base fue inicializado desde `yolov8n.pt` preentrenado en COCO y ajustado por el autor original `rabahdev` sobre el dataset **D-Fire** durante 50 épocas, con tamaño de imagen 640 y batch 16. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de visión.

La exportación a ONNX se realizó con `ultralytics==8.4.244`, `torch 2.16.0+cpu`, `onnx 1.23.2` y Python 3.13.5, con `dynamic=False` (batch y resolución fijos). La salida es un tensor `[1, 6, 8400]` donde, para cada una de las 8400 anclas, se devuelven `cx, cy, w, h` en píxeles del espacio 640×640 seguidos de las puntuaciones de las clases smoke y fire. El modelo **no incluye NMS**: el consumidor debe aplicar filtrado por confianza y supresión de no máximos por clase. El export fue validado con OpenCV 5.1.0 (`cv2.dnn.readNetFromONNX`) sobre 12 imágenes del conjunto de test de D-Fire, con diferencias máximas de salida de aproximadamente 3e-3 frente al `.pt` y detecciones idénticas tras NMS a confianza 0,25.

## Capacidades

- Detección de objetos de dos clases: humo (`smoke`) y fuego (`fire`).
- Inferencia sobre imágenes RGB con preprocesado letterbox a 640×640, escala por `min(640/h, 640/w)`, relleno gris (114,114,114) en la esquina superior izquierda y normalización a [0,1].
- Ejecución en CPU mediante OpenCV DNN, sin necesidad de PyTorch ni de GPU.
- Compatible con cualquier runtime ONNX (ONNX Runtime, OpenCV DNN, TensorRT, etc., aunque el autor solo verificó OpenCV).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.
- No incluye modo thinking ni capacidades de visión general más allá de la detección de las dos clases mencionadas.

## Casos de uso

- **Vigilancia de cámaras en tiempo real en plataformas autoalojadas**: el modelo se integra en Rückgrat (plataforma de IA autoalojada del mismo autor) para procesar flujos de cámara en CPU con OpenCV DNN, detectando humo y fuego sin depender de servicios en la nube.
- **Sistemas de alerta temprana en entornos industriales**: al ser un modelo de 3,0 M de parámetros y entrada fija 640×640, puede desplegarse en dispositivos de borde (Raspberry Pi, mini-PC) que analicen fotogramas periódicamente y disparen alertas cuando la confianza supere un umbral configurable.
- **Monitorización forestal o de espacios abiertos con cámaras IP**: el bajo coste de inferencia permite ejecutar el detector sobre múltiples cámaras en paralelo en un único servidor CPU, aplicando NMS por clase tras la salida `[1, 6, 8400]`.
- **Preprocesado para pipelines de verificación de incendios**: el modelo puede actuar como primer filtro que descarta fotogramas sin humo ni fuego antes de enviar los positivos a un modelo mayor o a un operador humano, reduciendo el consumo de ancho de banda y cómputo.
- **Prototipado rápido con OpenCV**: al cargarse con `cv2.dnn.readNetFromONNX`, se integra en scripts Python existentes sin instalar PyTorch, lo que acelera la validación de ideas en entornos con dependencias mínimas.
- **Análisis offline de grabaciones**: procesamiento por lotes de vídeos almacenados para localizar segmentos con presencia de humo o fuego, útil en auditorías post-incidente o en la generación de informes automáticos.
- **Integración en sistemas de gestión de emergencias**: el detector puede emitir eventos con coordenadas de las cajas delimitadoras (mapeadas a la imagen original dividiendo por el factor de letterbox) que alimenten paneles de operaciones o sistemas de despacho.

## Benchmarks y rendimiento

Los resultados proceden de la model card del modelo original (`rabahdev/fire-smoke-yolov8n`) sobre el split de test de D-Fire (4.306 imágenes) y **no han sido re-medidos** para esta exportación ONNX:

| Metrica | Global | Smoke | Fire |
|---|---|---|---|
| mAP50 | 0,754 | — | — |
| mAP50-95 | 0,430 | 0,499 | 0,362 |
| Precision | 0,766 | — | — |
| Recall | 0,688 | — | — |

La validación del export ONNX se limitó a comprobar la equivalencia numérica con el `.pt` (diferencia máxima ~3e-3 y detecciones idénticas tras NMS a confianza 0,25 sobre 12 imágenes), no a una evaluación completa de métricas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; con 3,0 M de parámetros en float32 y entrada 640×640, el modelo ocupa del orden de decenas de MB en memoria, por lo que es viable incluso en CPU.
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) puede ejecutarlo sobradamente; el autor lo ejecuta en CPU con OpenCV DNN.
- **Cabe en consumer GPU**: sí, en cualquier GPU con soporte ONNX Runtime o TensorRT; también en CPU sin GPU dedicada.
- **Opciones de despliegue**: OpenCV DNN (`cv2.dnn.readNetFromONNX`, verificado por el autor), ONNX Runtime, TensorRT, y en general cualquier runtime compatible con ONNX opset 12. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada; dependen del hardware y del runtime.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa fiable. Como referencia estructural, el propio modelo base `rabahdev/fire-smoke-yolov8n` en formato PyTorch (`best.pt`) es la alternativa directa más cercana: misma arquitectura, mismos pesos y mismas métricas, pero requiere PyTorch en lugar de un runtime ONNX. Otras variantes de la familia YOLOv8 (s, m, l, x) ofrecen mayor capacidad a cambio de más parámetros, pero no se aportan cifras concretas en esta ficha.

## Limitaciones y advertencias

- **Licencia AGPL-3.0**: heredada de Ultralytics YOLOv8; impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribución de productos derivados. Es un caveat importante para producción.
- **Riesgo de alucinación**: como todo detector de objetos, puede producir falsos positivos (humo confundido con niebla, vapor o nubes) y falsos negativos en condiciones de baja visibilidad, humo tenue o fuego pequeño.
- **Sin NMS integrado**: el consumidor debe implementar filtrado por confianza y supresión de no máximos por clase; omitirlo produce detecciones duplicadas.
- **Entrada fija**: el export se realizó con `dynamic=False`, por lo que la entrada está fijada a `[1, 3, 640, 640]` y batch 1. No admite resoluciones ni lotes variables sin reexportar.
- **Preprocesado específico**: el letterbox coloca la imagen escalada en la esquina superior izquierda con relleno gris (114,114,114); desviarse de este esquema degrada las detecciones.
- **Sesgos del dataset**: el modelo se entrenó únicamente sobre D-Fire (CC0 1.0), por lo que su generalización a dominios visuales distintos (cámaras térmicas, imágenes nocturnas, escenas industriales específicas) no está garantizada.
- **Métricas no re-medidas**: los benchmarks reportados provienen del modelo original y no se han verificado de nuevo para el export ONNX.
- **Reproducibilidad del export**: Ultralytics escribe la fecha de exportación en los metadatos ONNX, por lo que una reexportación produce el mismo cómputo pero distinto sha256; el autor recomienda usar `best.pt` como fuente preferente.
- **Idiomas**: no aplica; es un modelo de visión sin capacidades lingüísticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tanzfisch/fire-smoke-yolov8n-onnx
- Modelo base: https://huggingface.co/rabahdev/fire-smoke-yolov8n
- Revisión fijada del modelo base: https://huggingface.co/rabahdev/fire-smoke-yolov8n/tree/13017fe8af477c25f5298d168e2dfede4b000753
- Archivo `best.pt` original: https://huggingface.co/rabahdev/fire-smoke-yolov8n/blob/13017fe8af477c25f5298d168e2dfede4b000753/best.pt
- Dataset D-Fire: https://github.com/gaia-solutions-on-demand/DFireDataset
- Plataforma Rückgrat (consumidor del export): https://github.com/tanzfisch/Rueckgrat
- Ultralytics YOLOv8 (licencia AGPL-3.0): https://github.com/ultralytics/ultralytics
