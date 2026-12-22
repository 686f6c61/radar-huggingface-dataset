# zhuzhu-studio/maplestory-classic-vision-model

## Resumen

MapleStory Classic Vision Model es un detector de objetos basado en Ultralytics YOLO26s, desarrollado por zhuzhu-studio y publicado bajo licencia AGPL-3.0. Está entrenado específicamente para identificar dos clases en capturas de pantalla del servidor clásico de MapleStory (juego 2D de desplazamiento lateral): monstruos (`monster`) y cuerdas (`rope`). El objetivo es proporcionar información visual estructurada a sistemas de decisión automática o scripts de automatización.

El modelo se distribuye en formato PyTorch (`base.pt`) y ONNX (opset 12, batch estático 1), con una entrada fija de 640 × 640 píxeles en su versión v2. Cuenta con 13 14 imágenes de entrenamiento y 14 230 cajas anotadas, y alcanza un mAP@0.5 de 0.985 en el conjunto de validación. Su relevancia radica en ser un ejemplo de modelo de visión por computador altamente especializado en un dominio concreto (videojuego 2D), con métricas de precisión y recall superiores al 97 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26s (fine-tuning de `yolo26s.pt`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos PyTorch y ONNX en float32) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`base.pt`), ONNX (opset 12, simplify=True, batch=1 estático) |
| Entrada | Imagen RGB 640 × 640 (v2), 960 × 960 (v1), NCHW float32 |
| Clases | 2: `0 = monster`, `1 = rope` |
| Framework de inferencia | Ultralytics / ONNX Runtime |
| Umbrales por defecto | Confianza 0.25, NMS IoU 0.45 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26s de Ultralytics, una red de detección de objetos de una sola etapa basada en transformer/CNN según la versión del framework (Ultralytics 8.4.249). Se partió de los pesos preentrenados `yolo26s.pt` (v8.4.0) y se realizó fine-tuning sobre un dataset propio de capturas del juego. La entrada es fija a 640 × 640 píxeles con letterbox y normalización simple `pixel / 255.0` (sin mean/std), y la salida es un tensor `[1, 6, 8400]` con coordenadas `cx, cy, w, h` en píxeles de la imagen de entrada y dos columnas de confianza (una por clase), sin objectness ni DFL.

El entrenamiento se realizó durante 100 épocas con batch automático, aumento de datos HSV con `hsv_h=0.0` (para preservar los colores fijos del juego 2D) y `hsv_s=0.1`, mosaic desactivado en las últimas 20 épocas y early stopping con paciencia 25. El dataset consta de 1 314 imágenes (1 052 de entrenamiento y 262 de validación, split 8:2 con semilla 42) con 14 230 cajas anotadas: 8 157 de `monster` y 6 073 de `rope`. No se aplicó RLHF ni DPO (no aplica a un detector).

## Capacidades

- Detección de objetos en tiempo real sobre capturas de pantalla del servidor clásico de MapleStory.
- Identificación de dos clases: monstruos y cuerdas.
- Salida de cajas delimitadoras con coordenadas en píxeles de la imagen de entrada (640 × 640) y confianza por clase.
- Inferencia en CPU y GPU mediante ONNX Runtime o Ultralytics.
- No incluye NMS en el grafo exportado; el postprocesado (filtrado por confianza y NMS) debe implementarse en el cliente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni capacidades de visión general fuera del dominio del juego.

## Casos de uso

- Automatización de farmeo en MapleStory clásico: el modelo detecta monstruos y cuerdas en cada fotograma y permite a un script decidir objetivos y rutas de desplazamiento. Su precisión (mAP@0.5 de 0.985) y velocidad (~58 ms por frame en CPU) lo hacen adecuado para bucles de control en tiempo casi real.
- Sistemas de navegación por plataformas: la detección de cuerdas permite identificar puntos de escalada y planificar rutas verticales en el mapa.
- Análisis de grabaciones de partidas: procesar vídeos offline para extraer estadísticas de encuentros con monstruos, densidad de enemigos por zona o uso de cuerdas.
- Detección de amenazas en tiempo real para bots de combate: identificar monstruos cercanos y priorizar objetivos según distancia y confianza.
- Desarrollo de asistentes de juego (overlays): mostrar información visual sobre la pantalla del jugador sin modificar el cliente del juego.
- Investigación en visión por computador para videojuegos 2D: servir como baseline para experimentos de detección de objetos en entornos con arte pixelado y fondos repetitivos.
- Integración en pipelines de pruebas automatizadas de bots: validar que un agente detecta correctamente los elementos del entorno antes de desplegarlo.

## Benchmarks y rendimiento

| Metrica | v1 (960×960) | v2 (640×640) |
|---|---|---|
| Precision | 0.979 | 0.971 |
| Recall | 0.980 | 0.970 |
| mAP@0.5 | 0.988 | 0.985 |
| mAP@0.5:0.95 | 0.829 | 0.827 |
| Inferencia ONNX Runtime (CPU, batch=1) | ~152 ms | ~58 ms |

Las métricas corresponden al conjunto de validación de 262 imágenes (split 8:2) evaluado por el flujo de entrenamiento de Ultralytics. La velocidad se midió con ONNX Runtime 1.32.0 en `CPUExecutionProvider` sobre un Intel con 12 hilos lógicos, promediando 50 inferencias y excluyendo preprocesado, postprocesado y NMS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño del repositorio (0.1 GB) y la arquitectura YOLO26s, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100). No se requieren GPUs de datacenter.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, e incluso en CPU con ~58 ms por frame (v2).
- Opciones de despliegue: ONNX Runtime (probado), Ultralytics (PyTorch), TensorRT (no documentado pero compatible con ONNX), OpenVINO (no documentado).
- Latencia y throughput estimados: ~58 ms por frame en CPU Intel de 12 hilos (v2); en GPU la latencia será considerablemente menor, aunque no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MapleStory Classic Vision Model (v2) | no disponible | no aplica | mAP@0.5 0.985 en dominio propio | AGPL-3.0 | Hugging Face |
| YOLOv8n / YOLO11n (Ultralytics) | ~3 M | no aplica | COCO mAP@0.5 ~0.5-0.6 | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLO26s base (sin fine-tuning) | no disponible | no aplica | COCO mAP@0.5 ~0.6-0.7 | AGPL-3.0 | Ultralytics |
| Detectores genéricos (p. ej. Faster R-CNN) | ~40 M | no aplica | COCO mAP@0.5 ~0.6 | Apache 2.0 / MIT | TorchVision |

La comparación directa no es posible porque los modelos genéricos están entrenados sobre COCO y no detectan las clases específicas del juego. El modelo de zhuzhu-studio supera ampliamente en su dominio a cualquier detector genérico sin fine-tuning, a costa de una especialización total y de una licencia AGPL-3.0.

## Limitaciones y advertencias

- Sesgo de dominio: el modelo solo detecta `monster` y `rope` en capturas del servidor clásico de MapleStory con resolución 1366×768 (recortada a 1366×700). No generaliza a otros juegos, resoluciones o versiones del cliente.
- Riesgo de alucinación: como detector, puede producir falsos positivos en fondos con texturas similares a monstruos o cuerdas; los umbrales de confianza y NMS deben ajustarse según el escenario.
- Limitación de contexto: la entrada es fija a 640 × 640 (v2) o 960 × 960 (v1); imágenes de mayor resolución requieren letterbox y pueden perder detalle en objetos pequeños.
- Restricciones de licencia: AGPL-3.0 exige compartir el código fuente de las obras derivadas que se distribuyan o se ofrezcan como servicio en red. Para uso comercial propietario es necesario contactar con el autor o buscar una licencia alternativa.
- Las capturas originales y las anotaciones no se distribuyen por derechos de autor del material del juego; esto limita la reproducibilidad del entrenamiento.
- El modelo no incluye NMS en el grafo ONNX; es obligatorio implementar el postprocesado en el cliente para obtener resultados utilizables.
- No se han publicado datos sobre cuantización, latencia en GPU ni throughput en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zhuzhu-studio/maplestory-classic-vision-model
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- Pesos preentrenados YOLO26s: https://github.com/ultralytics/assets (v8.4.0)
- ONNX Runtime: https://onnxruntime.ai/
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
