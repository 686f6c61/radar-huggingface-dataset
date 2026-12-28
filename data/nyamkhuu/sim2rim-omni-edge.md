# nyamkhuu/sim2rim-omni-edge

## Resumen

sim2rim-omni-edge es un modelo de percepción visual multitarea para baloncesto desarrollado por el usuario nyamkhuu, construido sobre un único backbone compartido DINOv3 ConvNeXt-Tiny (zeromodels/dinov3-convnext-tiny-pretrain-lvd1689m) con un stem de alta resolución de 640×384. En una sola pasada hacia delante predice conjuntamente 57 keypoints de pista y aro en 3D, detección de cajas sin NMS (jugador, árbitro, aro y balón) y seguimiento temporal de balón en ventanas de 3 fotogramas.

Su rasgo diferencial es que se entrenó exclusivamente con vídeo sintético (dataset nyamkhuu/sim2rim-hoops-10h-720p, 85.230 tripletes de entrenamiento y 11.340 de validación, cero imágenes reales) y, aun así, generaliza en zero-shot a retransmisiones reales de la NBA. Con 32,7 millones de parámetros y un repositorio de 0,3 GB, está orientado a inferencia en el borde (edge) y despliegue en navegador mediante ONNX Runtime WebGPU.

Es relevante ahora porque demuestra que el entrenamiento 100 % sintético con un backbone de visión moderno (DINOv3) puede superar a modelos YOLO preentrenados en COCO en detección de jugadores en emisión real, además de resolver calibración de cámara, detección y tracking en una arquitectura unificada y ligera.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ConvNeXt-Tiny compartido + stem de alta resolución 640×384 + FPN con adaptadores residuales conmutados por canal; cabezas: keypoints (57), Box-DETR sin NMS (64 queries), tracker temporal de balón |
| Parámetros totales | 32.729.577 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; ventana temporal de 3 fotogramas en el tracker) |
| Tipos de cuantización | FP32 (ONNX); BF16 en inferencia PyTorch; no se documentan GGUF ni INT8 |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | dinov3-license (etiqueta `license: other`) |
| Formato de pesos | safetensors (model.safetensors) y ONNX estático opset 17 puro FP32 (model.onnx) |

## Arquitectura y entrenamiento

El modelo parte de un backbone DINOv3 ConvNeXt-Tiny preentrenado y le añade un stem de alta resolución de 640×384 para preservar detalle espacial en la pista. Sobre el FPN compartido cuelgan tres cabezas desacopladas mediante adaptadores residuales conmutados por canal: una cabeza de 57 keypoints (47 puntos planos de pista más 10 esquinas 3D de aro y tablero, que permiten calibración de cámara K, R, t y homografía H, e incluyen el subconjunto exacto Roboflow-33), una cabeza Box-DETR con 64 queries y emparejamiento uno-a-uno (sin NMS) entrenada con queries de denoising contrastivo (CDN) de forma estática, y una cabeza temporal de seguimiento de balón inspirada en TrackNetV4/TOTNet que opera sobre un buffer circular de características de 32 canales a 96×160 con ventana [F_{t-2}, F_{t-1}, F_t], sin ejecuciones extra del backbone.

El entrenamiento se realizó íntegramente sobre el dataset sintético sim2rim-hoops-10h-720p (85.230 tripletes de entrenamiento, 11.340 de validación), sin imágenes reales. El balanceo multitarea se gestiona con FAMO (Fast Adaptive Multitask Optimization) en tiempo O(1). La topología de keypoints es compartida entre NBA, WNBA, NCAA y FIBA. No se documenta uso de RLHF/DPO ni datos adicionales de entrenamiento.

## Capacidades

- Detección de objetos multitarea en una sola pasada: jugador, árbitro, aro y balón.
- Detección end-to-end sin NMS mediante Box-DETR de 64 queries.
- Detección de 57 keypoints de pista y aro 3D (47 planos + 10 elevados), con subconjunto Roboflow-33 configurable.
- Calibración de cámara en un solo fotograma (K, R, t) y homografía de pista H.
- Seguimiento temporal de balón en streaming sobre 3 fotogramas, con salida subpíxel (x, y) y visibilidad de 4 clases (out_of_frame, clear, hard_blur, occluded).
- Rechazo de planos cortos y cutaways mediante la tasa de bloqueo de pista.
- Generalización zero-shot de vídeo sintético a retransmisión real de la NBA.
- Compatible con ONNX Runtime WebGPU GraphCapture (buffer circular solo en GPU).
- No incluye capacidades de lenguaje, visión-lenguaje ni tool calling.

## Casos de uso

- Analítica deportiva en retransmisiones en directo: detección simultánea de jugadores, árbitros, aro y balón en una única pasada a 86 FPS permite procesar emisiones 720p en tiempo real sin postprocesado NMS.
- Calibración automática de cámara para estadísticas espaciales: los 57 keypoints permiten estimar K, R, t y la homografía H por fotograma, habilitando proyección de trayectorias al plano de pista para métricas de tiro y posicionamiento.
- Seguimiento de balón en vídeo con oclusiones: la cabeza temporal de 3 fotogramas con clases de visibilidad mantiene el tracking con 74-81 % de recall en clips reales de la NBA y hasta 96,2 % en la unión con la cabeza de detección.
- Detección de jugadores y árbitros para análisis táctico: separar árbitros de jugadores (AP@50 de 54,3 %/50,7 % en validación/test real) evita contaminar métricas de ocupación y clustering de equipos.
- Despliegue en navegador o dispositivos de borde: el ONNX FP32 estático de 125 MB con diferencia máxima de 5,1e-5 frente a PyTorch y soporte WebGPU permite ejecutar el pipeline completo en cliente sin servidor GPU.
- Filtrado automático de contenido en la ingesta de vídeo: la tasa de bloqueo de pista (0,8 % en cutaways frente a 99,7 % en juego en vivo) sirve para descartar planos que no son de juego antes de alimentar pipelines de análisis.
- Generación de datos etiquetados a bajo coste: al entrenar 100 % en sintético y transferir a real, el modelo puede usarse como anotador automático para construir datasets reales de baloncesto.

## Benchmarks y rendimiento

### Detección zero-shot en NBA real (Roboflow basketball-player-detection-2 v20)

| Modelo (zero-shot en NBA real) | Datos de entrenamiento | Jugador AP@50 valid (186 img) | Jugador AP@50 test (169 img) | Árbitro AP@50 valid/test | Aro AP@50 valid/test |
|---|---|---:|---:|---:|---:|
| Sim2Rim-Omni Edge | 100 % sintético Sim2Rim | 80,3 % | 85,7 % | 54,3 % / 50,7 % | 42,7 % / 42,2 % |
| YOLO26-L-seg | COCO (real) | 76,2 % | 83,0 % | — | — |
| YOLO26n-seg | COCO (real) | 36,9 % | 43,4 % | — | — |
| YOLO11n-seg | COCO (real) | 34,9 % | 44,0 % | — | — |

Nota del autor: en imagen fija sin movimiento temporal (F_{t-2}=F_{t-1}=F_t), la cabeza 3 localiza el balón al 24,6 % @ 20px y 28,1 % @ 40px (317 fotogramas con balón), y la cabeza 2 obtiene AP50 de caja de 1,4 % / 4,9 % frente a 1,3 % / 1,0 % de YOLO26-L-seg. En vídeo en vivo el recall temporal sube a 74-81 % (85-96 % en unión).

### Calibración zero-shot en NBA real (Roboflow basketball-court-detection-2 v22)

| Split (NBA real) | Imágenes | Error mediano RF-33 (720p) | PCK@5px | PCK@10px | PCK@20px | Presence F1 |
|---|---:|---:|---:|---:|---:|---:|
| valid | 124 | 5,85 px | 44,2 % | 74,7 % | 92,3 % | 0,923 |
| test | 116 | 6,04 px | 42,3 % | 72,8 % | 92,0 % | 0,927 |

### Evaluación en streaming sobre vídeo real de la NBA

| Clip | Fotogramas | Tasa de bloqueo de pista | Recall temporal de balón (cabeza 3) | Recall unión (H2 ∪ H3) | Media jugadores / árbitros (bloqueado) |
|---|---:|---:|---:|---:|---:|
| Suns vs Mavericks (en directo) | 600 | 99,7 % | 80,6 % | 90,8 % (vs 15,9 % de YOLO26-L COCO) | 13,7 / 2,5 |
| Celtics vs Knicks (playoffs 720p) | 238 | 100,0 % | 74,0 % | 96,2 % | 13,8 / 5,2 |
| Clip NBA 1080p | 600 | 90,0 % | 78,2 % | 84,8 % | 22,9 / 3,6 |
| Suns vs Mavericks intro (cutaways) | 600 | 0,8 % (rechazo limpio) | — | — | — |

### Validación sintética retenida (11.340 tripletes)

| Cabeza | Métricas clave |
|---|---|
| Keypoints de pista 57 (ext57 / rf33) | Error mediano 1,85 px, PCK@5px 89,9 % / 90,0 %, PCK@10px 95,8 %, PCK@20px 99,2 %, Presence F1 0,998 |
| Box-DETR sin NMS (mAP@50 88,0 %) | Jugador 95,9 %, árbitro 94,6 %, aro 91,8 %, caja de balón 69,7 % |
| Tracker temporal de balón | Error mediano 0,96 px, Acc@5px 95,3 %, Acc@10px 97,2 %, Acc@20px ocluido 76,5 %, precisión de visibilidad 4 clases 83,8 % |

### Latencia de inferencia (pasada única, 640×384)

| Runtime | Precisión | Latencia (bs=1) | Throughput |
|---|---|---:|---:|
| NVIDIA L4 (PyTorch torch.compile) | BF16 | 11,63 ms | 86,0 FPS |
| NVIDIA L4 (PyTorch eager) | FP32 | 24,0 ms | 41,7 FPS |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 32,7 millones de parámetros y pesos de 125 MB, la huella en memoria es reducida (del orden de cientos de MB contando activaciones a 640×384), apta para GPUs de gama media y para ejecución en navegador vía WebGPU.
- GPU recomendadas: NVIDIA L4 (medición oficial de 11,63 ms a BF16); por tamaño, también cabe holgadamente en RTX 4090, A100, H100 y GPUs consumer como RTX 3060 en adelante.
- Cabe en GPU consumer: sí, dado el tamaño del modelo (125 MB en FP32).
- Opciones de despliegue: PyTorch (torch.compile o eager), Transformers (AutoImageProcessor / AutoModel con custom_code), ONNX Runtime con WebGPU GraphCapture; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: 86,0 FPS (11,63 ms) en BF16 con torch.compile en L4; 41,7 FPS (24,0 ms) en FP32 eager en L4.
- Se necesita un buffer circular temporal de 3 fotogramas de características de 32 canales a 96×160.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sim2Rim-Omni Edge | 32,7 M | 3 fotogramas temporales | Jugador AP@50 80,3 % / 85,7 % zero-shot; 57 keypoints; tracking 74-81 % | dinov3-license (other) | Hugging Face (nyamkhuu/sim2rim-omni-edge) |
| YOLO26-L-seg | No disponible | Imagen estática | Jugador AP@50 76,2 % / 83,0 % | No disponible | COCO baseline |
| YOLO26n-seg | No disponible | Imagen estática | Jugador AP@50 36,9 % / 43,4 % | No disponible | COCO baseline |
| YOLO11n-seg | No disponible | Imagen estática | Jugador AP@50 34,9 % / 44,0 % | No disponible | COCO baseline |

Los tres modelos YOLO citados no ofrecen keypoints de pista, calibración de cámara ni tracking temporal de balón; sim2rim-omni-edge los incorpora en un único modelo ligero.

## Limitaciones y advertencias

- Datos de entrenamiento 100 % sintéticos: aunque la transferencia zero-shot a NBA real es sólida en jugadores y pista, el rendimiento en detección de balón en imagen fija es bajo (caja AP50 de 1,4 % / 4,9 %) y depende del contexto temporal (ventana de 3 fotogramas).
- El recall del balón en streaming real oscila entre 74 % y 81 %; el 96,2 % solo se alcanza al unir las cabezas 2 y 3, con un pico de rendimiento en escenas de playoffs concretas y caída a 84,8 % en 1080p.
- No hay capacidades de lenguaje, tool calling ni agentes; el modelo solo genera detecciones y coordenadas.
- Sesgos conocidos: no se documentan análisis de sesgo; los entrenamientos sintéticos pueden no cubrir todas las ligas, condiciones de iluminación o ángulos de cámara reales (se observó un 90 % de bloqueo de pista en 1080p frente a 99,7-100 % en 720p).
- Riesgo de alucinación: no aplica en el sentido generativo, pero las cabezas pueden producir detecciones o keypoints espurios en planos que no son de juego; se mitiga con la tasa de bloqueo de pista.
- Restricción de licencia: dinov3-license (etiqueta `license: other`); conviene revisar las condiciones de uso comercial antes de producción, ya que no es una licencia permisiva estándar tipo Apache o MIT.
- El modelo aparece con 0 descargas y 0 likes y fue creado y actualizado el mismo día (2026-12-28); es un lanzamiento muy reciente sin validación comunitaria.
- La model card está truncada en la sección de quickstart; la API exacta de uso en Transformers no está completamente disponible en la información proporcionada.
- Aunque la model card no menciona etiquetas think, si aparece contenido de razonamiento en futuras versiones conviene tratarlo con cautela; aquí no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/nyamkhuu/sim2rim-omni-edge
- Backbone DINOv3 ConvNeXt-Tiny: https://huggingface.co/zeromodels/dinov3-convnext-tiny-pretrain-lvd1689m
- Dataset de entrenamiento: https://huggingface.co/datasets/nyamkhuu/sim2rim-hoops-10h-720p
- Dataset de evaluación de jugadores: Roboflow basketball-player-detection-2 v20 (no se proporciona URL directa)
- Dataset de evaluación de pista: Roboflow basketball-court-detection-2 v22 (no se proporciona URL directa)
- Imágenes de resultados zero-shot: assets/sheet_celtics_knicks_720p.jpg y assets/sheet_suns_mavs_live35s.jpg en el repositorio (rutas relativas)
- No se proporcionan enlaces a papers, blogs, repositorios de código ni demos adicionales en la información disponible.
