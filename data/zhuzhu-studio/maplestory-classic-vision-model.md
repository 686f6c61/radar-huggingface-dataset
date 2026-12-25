# zhuzhu-studio/maplestory-classic-vision-model

## Resumen

MapleStory Classic Vision Model es un detector de objetos basado en la familia Ultralytics YOLO26 (variantes `yolo26n` y `yolo26s`) desarrollado por zhuzhu-studio para identificar monstruos en capturas de pantalla de MapleStory Classic, el servidor de nostalgia del juego de rol 2D de desplazamiento lateral. El modelo resuelve un problema de percepción visual acotado: convertir fotogramas de juego en información estructurada (cajas delimitadoras con clase `monster`) que alimente sistemas de decisión automática o scripts de automatización.

La versión vigente, v3, es un detector de una sola clase con entrada estática de 608 × 1152 píxeles y dos variantes de peso: v3 sobre `yolo26n.pt` (ligera) y v3s sobre `yolo26s.pt` (mayor precisión). Se distribuye en PyTorch (`base.pt`) y ONNX (opset 12, batch estático 1), con un tamaño de repositorio de 0,1 GB. Su relevancia actual radica en que combina anotación manual de capturas reales con 1800 imágenes sintéticas generadas mediante Cut-Paste, una técnica que permite cubrir el catálogo completo de monstruos pese a disponer de pocas capturas reales.

Las métricas declaradas por el autor son mAP50 de 98 %, mAP50-95 de 72,8 %, precisión de 95,6 % y recall de 95,6 % sobre el conjunto de validación de la versión v3. El modelo se publica bajo licencia AGPL-3.0 y no incluye las capturas originales ni los materiales gráficos empleados en el entrenamiento por motivos de derechos de autor sobre los activos del juego.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26 (detector de objetos de una etapa); pesos base `yolo26n.pt` (v3) y `yolo26s.pt` (v3s) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 608 × 1152 (v3 y v3s) |
| Tipos de cuantización | no disponible; se distribuyen PyTorch `base.pt` y ONNX (opset 12, `simplify=True`, batch estático 1) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |
| Tarea | Detección de objetos (`object-detection`) |
| Clases | v3 y v3s: 1 clase (`0 = monster`); v1 y v2: 2 clases (`0 = monster`, `1 = rope`) |
| Marco de entrenamiento | Ultralytics 8.4.249 (`ultralytics>=8.4`) |
| Motores de inferencia | Ultralytics y ONNX Runtime |
| Umbrales por defecto | Confianza 0,25; NMS IoU 0,45 |
| Salida ONNX (v3/v3s) | `[1, 5, 14364]` (76×144 + 38×72 + 19×36 anclas) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 de Ultralytics, un detector de objetos de una etapa con tres escalas de detección (76×144, 38×72 y 19×36 celdas para una entrada de 608 × 1152), que suma 14 364 anclas por imagen. La versión v3 se inicializa desde `yolo26n.pt` y la v3s desde `yolo26s.pt`, compartiendo exactamente el mismo conjunto de datos y configuración de entrenamiento. El entrenamiento se ejecutó durante 100 épocas con tamaño de entrada 1152 (`TRAIN_RECT=False`, letterbox cuadrado por defecto en Ultralytics) y se exportó a una resolución estática de 608 × 1152. La aumentación de color desactiva la perturbación de tono (`hsv_h=0.0`) y aplica una saturación suave (`hsv_s=0.1`), coherente con la paleta cromática fija de un juego 2D; Mosaic se desactiva en las últimas 20 épocas (`close_mosaic=20`).

El conjunto de datos v3 combina 1252 capturas reales positivas y 267 negativas, anotadas manualmente, con 1800 imágenes sintéticas generadas por Cut-Paste a partir de 135 sprites transparentes de monstruos, 5422 sprites de objetos (usados solo como distractores, sin etiqueta) y 113 fondos sin monstruos. El pipeline de curación es notable: filtrado de fotogramas duplicados por SHA256 y pHash con re-verificación por bloques 3×3, descarte de imágenes negras, sobreexpuestas, planas o corruptas, segmentación en 166 sesiones mediante OCR con RapidOCR sobre el título del minimapa, y partición train/val con sesiones como unidad indivisible y búsqueda local para aproximar una proporción 85:15 de positivos y ~5 % de negativos en cada conjunto (1120 y 198 imágenes respectivamente). La síntesis Cut-Paste aplica a cada monstruo volteo horizontal, escala 0,82–1,18, estiramiento de aspecto 0,88–1,12, cizalladura de hasta 0,12, jitter de brillo y contraste, destello de impacto (probabilidad 0,22), desvanecimiento semitransparente (0,20), oclusión por números de daño (0,35) y por efectos de habilidad (0,25); un 75 % de las imágenes incorpora hasta 10 objetos distractores y un ~5 % son negativos puros. La semilla fija es 42.

No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un detector de objetos. Tampoco se especifica el número de tokens ni la composición detallada del dataset de las versiones anteriores v1 y v2, de las que solo se conocen sus especificaciones: v1 con entrada 960 × 960 y salida ONNX `[1, 6, 18900]`, y v2 con 640 × 640 y `[1, 6, 8400]`, ambas con dos clases (`monster` y `rope`) y entrenadas sobre 1314 fotogramas con 14 230 cajas (8157 `monster` y 6073 `rope`), divididas 8:2 con `seed=42`.

## Capacidades

- Detección de monstruos en capturas 2D de desplazamiento lateral de MapleStory Classic, con una clase (`monster`) en v3 y v3s.
- Detección de cuerdas (`rope`) en las versiones históricas v1 y v2, orientada a la planificación de movimiento del personaje.
- Localización mediante cajas delimitadoras en coordenadas normalizadas y salida compatible con el formato de Ultralytics.
- Inferencia sobre imagen fija de 608 × 1152 con ONNX Runtime (batch estático 1), lo que permite despliegue ligero sin dependencias de PyTorch.
- Robustez a perturbaciones visuales del juego: escalado, volteo, cizalladura, destellos de impacto, semitransparencia, números de daño y efectos de habilidad, incorporadas durante la síntesis.
- Discriminación frente a elementos decorativos del escenario mediante 5422 sprites de objetos usados como distractores sin etiqueta.
- Sin capacidades de generación de texto, razonamiento lingüístico, tool calling, agentes, visión multimodal general ni procesamiento de audio: es estrictamente un detector de objetos.

## Casos de uso

- Bots de farmeo de monstruos: el modelo identifica cada instancia de `monster` en el fotograma y devuelve sus coordenadas, que un módulo de decisión traduce en objetivos de ataque o desplazamiento. La salida ONNX de 14 364 anclas permite procesar un fotograma completo por pasada.
- Automatización de rutas de nivelación: combinado con las versiones v1/v2 (que detectan `rope`), el sistema puede reconocer tanto enemigos como puntos de escalada y planificar trayectos sobre plataformas.
- Telemetría y análisis de partidas: un pipeline de grabación puede aplicar el modelo a cada fotograma para contar monstruos por pantalla y reconstruir la densidad de enemigos por mapa, útil para estudiar tiempos de respawn.
- Cartografía de mapas mediante visión: ejecutando el detector junto a una lectura OCR del título del minimapa (el propio autor usa RapidOCR en el pipeline de datos), se pueden asociar detecciones a zonas concretas del juego.
- Generación de conjuntos de datos activos: el modelo puede pre-etiquetar capturas nuevas y reducir el coste de anotación humana a una tarea de revisión, un bucle habitual de active learning.
- Sistemas de alerta anti-bot en clientes o servidores: la misma detección permite monitorizar patrones de interacción o auditar capturas de usuario para estudios de presencia de automatización.
- Detección embebida en tiempo real de baja latencia: al ser un YOLO26n exportado a ONNX con batch 1 y 0,1 GB de peso, encaja en dispositivos modestos para prototipos de automatización local.

## Benchmarks y rendimiento

El autor publica métricas de validación de la versión v3 en los badges de la model card. No se dispone de comparativas frente a otros detectores en la información proporcionada.

| Métrica | Valor declarado (v3) |
|---|---|
| mAP50 | 98 % |
| mAP50-95 | 72,8 % |
| Precisión | 95,6 % |
| Recall | 95,6 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y otros) en la información disponible, ni tablas comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; por el tamaño del repositorio (0,1 GB) y la arquitectura YOLO26n/s con entrada 608 × 1152, la inferencia es compatible con GPUs de gama entrada, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El modelo puede ejecutarse en CPU mediante ONNX Runtime, según los marcos de inferencia declarados (Ultralytics y ONNX Runtime).
- Encaje en GPU de consumo: no disponible de forma explícita; no se documenta ningún requisito mínimo de VRAM.
- Opciones de despliegue: Ultralytics (`.pt`) y ONNX Runtime (`.onnx`, opset 12, batch estático 1). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos de este tipo.
- Latencia y throughput: no disponibles. No se publican mediciones por GPU ni FPS.
- Umbrales recomendados: confianza 0,25 y NMS IoU 0,45.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural sin cifras verificadas, el modelo usa `yolo26n.pt` (v3) y `yolo26s.pt` (v3s) como pesos base de Ultralytics; no se documenta comparativa con otras familias como YOLOv8, YOLO11 o RT-DETR.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MapleStory Classic Vision Model (v3/v3s) | no disponible | 608 × 1152 fija | mAP50 98 %, mAP50-95 72,8 % | AGPL-3.0 | Onnex y PyTorch, 1 clase |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto de datos reales de v3 cubre solo la zona de Isla Dorada (金银岛 / Victoria Island según el texto original), según reconoce el autor. En mapas fuera de esa región, las capturas reales no representan el aspecto del monstruo y el modelo depende de imágenes sintéticas, con peor generalización en escenas reales.
- Los monstruos que no aparecen en las 135 sprites usadas para la síntesis cut-paste no están cubiertos en absoluto por la v3.
- La entrada es estática a 608 × 1152: reescalar capturas de otras resoluciones puede degradar la detección, especialmente en monstruos pequeños según el tramo de tamaño del dataset (pequeño < 32 px, medio 32–96 px, grande ≥ 96 px).
- Riesgo de falsos positivos y alucinaciones propias de los detectores: la model card no reporta las tasas de error por escenario ni los falsos positivos de validación; los umbrales 0,25 y 0,45 son los sugeridos por defecto y pueden requerir ajuste en producción.
- Licencia AGPL-3.0: uso comercial sujeto a obligaciones copyleft; cualquier distribución de un binario o servicio en red derivado debe cumplir con la licencia copyleft, y no está permitido cerrar el código sin revisión legal previa.
- Los activos visuales (capturas, sprites y anotaciones) no se redistribuyen por derechos de autor del juego; el repositorio solo contiene los pesos y archivos de modelo.
- Las versiones v1 y v2 están marcadas como obsoletas por el propio autor, con distinta resolución de entrada y detección de cuerdas: no son intercambiables con v3 sin revisar la salida y las clases.
- Idiomas y licencias regionales: el modelo no identifica texto ni etiquetas del juego; cualquier lectura de valor numérico o nombre de mapa requiere OCR adicional.
- No se garantiza el rendimiento fuera de la distribución de entrenamiento (resoluciones, texturas o versiones modificadas del cliente), y no hay validación independiente publicada más allá de las métricas declaradas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhuzhu-studio/maplestory-classic-vision-model
- Repositorio en GitHub: https://github.com/su-zhuzhu/maplestory-classic-vision-model
- Model card y especificaciones de versión: https://huggingface.co/zhuzhu-studio/maplestory-classic-vision-model/blob/main/README.md
