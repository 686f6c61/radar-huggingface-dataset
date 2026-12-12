# ninja990621/ScoreVision

## Resumen

ScoreVision es un detector de objetos basado en YOLO11n, exportado a ONNX, que identifica cinco clases de suciedad en imágenes de habitaciones: derrames de líquido, papeleras, basura, moho y manchas. Lo desarrolla el usuario ninja990621 como minero para el elemento `manako/Detect-room-dirtiness-detection` de la red Score (subnet 44 de Bittensor), un mercado descentralizado donde distintos mineros compiten por ofrecer la mejor detección sobre un conjunto de pruebas público.

El modelo es un fine-tune de `crimedetector/room-dirtinessR`, un YOLO11n público de Ultralytics para la misma tarea. La innovación principal no está en la arquitectura (que es la estándar de YOLO11n, un detector de una etapa con 640x640 de entrada y 8.400 anchors) sino en el proceso de reconstrucción: los pesos ONNX del modelo base, con convoluciones y batch-norm plegadas, se reensamblaron en una red Ultralytics entrenable que reproduce las salidas originales con una diferencia máxima de 4e-6, y después se afinó durante 20 épocas.

Es relevante en el contexto de la minería de Bittensor porque demuestra una técnica de "destilación inversa" desde un artefacto ONNX opaco hacia un checkpoint entrenable, algo útil cuando los pesos originales no están disponibles. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados sobre tests posteriores al entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector de una etapa, CNN) exportado a ONNX |
| Parametros totales | no disponible (YOLO11n estándar, del orden de 2,6 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640x640 px) |
| Tipos de cuantizacion | no disponible (solo se distribuye `model.onnx` en precisión original) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es YOLO11n, la variante "nano" de la familia YOLO11 de Ultralytics: un detector denso de una etapa que produce, para cada una de las 8.400 anchors de la rejilla de 640x640, una caja (centro, ancho y alto) y cinco puntuaciones de clase. El grafo ONNX no incluye NMS; el posprocesado (letterbox a 640x640 con borde gris 114, umbral de confianza 0,25, NMS por clase con IoU 0,5 y límite de 100 cajas) se implementa en `miner.py` con onnxruntime en CPU y 2 hilos.

El entrenamiento parte de los pesos exportados del modelo base `crimedetector/room-dirtinessR` (revisión `cb11ab1bb19d3b3f51a70f0567bc19c92f27fd89`). El autor reconstruyó una red Ultralytics entrenable a partir del ONNX plegado y verificó que reproduce las salidas crudas del original (diferencia máxima de 4e-6). Sobre esa red hizo un fine-tune de 20 épocas con SGD (lr0 0,002, schedule coseno, batch 32, 640 px, aumentación por defecto de Ultralytics con mosaic) manteniendo congeladas todas las capas batch-norm. Los datos son las imágenes de test públicas de Score para este elemento: las 20 pruebas más recientes hasta el bloque 9432300, cada una repetida 20 veces, siempre que su clave de respuestas reconstruida coincidiera con las puntuaciones publicadas por mineros de referencia (13 pruebas válidas), más 132 imágenes de test antiguas repetidas dos veces cada una. Las etiquetas son esas claves de respuestas reconstruidas, no anotaciones humanas independientes.

## Capacidades

- Detección de objetos en imágenes con cinco clases: derrame de líquido, papelera, basura, moho y mancha.
- Salida de cajas delimitadoras con puntuación de confianza por clase, hasta 100 detecciones por imagen tras NMS.
- Inferencia en CPU mediante onnxruntime, sin necesidad de GPU.
- Preprocesado y posprocesado incluidos en `miner.py` (letterbox, umbral, NMS por clase).
- Integración con el protocolo de minería de Score (subnet 44 de Bittensor).
- No soporta tool calling, agentes, texto, audio ni modo de razonamiento; es exclusivamente un detector visual.

## Casos de uso

- Minería en Score (SN44): el modelo se despliega como minero del elemento `manako/Detect-room-dirtiness-detection` y responde a las peticiones de detección de la subnet; es su propósito original y el escenario para el que fue entrenado.
- Auditoría automatizada de limpieza en alojamientos: procesar fotos de habitaciones de hoteles o pisos turísticos para detectar manchas, moho o basura antes de la entrega al huésped, usando la inferencia en CPU para lotes nocturnos.
- Control de calidad en servicios de limpieza profesional: pasar las fotos de parte de trabajo por el detector y generar alertas cuando aparezcan las clases "mould" o "liquid spillage" con confianza alta.
- Revisión de informes de siniestros en seguros: clasificar imágenes de siniestros de vivienda para localizar derrames o moho y priorizar la inspección presencial.
- Monitorización de espacios comunes en edificios: cámaras fijas que ejecutan el detector de forma periódica para detectar acumulación de basura o papeleras desbordadas.
- Base para un pipeline de anotación asistida: usar las detecciones como preetiquetas en un flujo de etiquetado humano para un dataset propio de suciedad en interiores, dado que el modelo ya distingue cinco clases relevantes.
- Experimentación en reconstrucción de modelos ONNX: el repositorio sirve como referencia técnica para reensamblar un YOLO exportado en un checkpoint entrenable, un caso de uso metodológico más que de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que "no existe ningún resultado sobre tests posteriores al entrenamiento" y remite a los registros de Score para comprobar el rendimiento en pruebas nuevas. No se dispone de métricas de mAP, precisión o recall sobre el conjunto de validación.

## Requisitos de hardware

- VRAM: no aplica en la configuración publicada; `miner.py` ejecuta onnxruntime en CPU con 2 hilos.
- GPU recomendadas: no disponible; el autor no documenta despliegue en GPU. Para una YOLO11n a 640 px, cualquier GPU consumer reciente (RTX 3060 o superior) sería sobrada, pero no está validado en este repositorio.
- Cabe en GPU consumer: sí, por tamaño de modelo (YOLO11n es del orden de megabytes), aunque el flujo oficial es CPU.
- Opciones de despliegue: onnxruntime (el usado por el autor), y potencialmente TensorRT, OpenVINO o vLLM no aplica (no es un LLM). No se documentan otras opciones.
- Latencia y throughput: no disponibles; dependen del hardware y de los 2 hilos configurados en `miner.py`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScoreVision (este) | YOLO11n + ONNX | 640x640 | 5 | AGPL-3.0 | Hugging Face, 0 descargas |
| crimedetector/room-dirtinessR | YOLO11n (Ultralytics) | 640x640 | 5 (mismas) | AGPL-3.0 (según aviso del ONNX) | Hugging Face, público |
| YOLO11n original de Ultralytics | YOLO11n | 640x640 | 80 (COCO) | AGPL-3.0 | Ultralytics / GitHub |

La comparación con otros detectores genéricos (por ejemplo, YOLOv8n o RT-DETR) no está disponible en la información proporcionada, y no se han publicado métricas que permitan comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- No hay resultados sobre tests posteriores al entrenamiento; el rendimiento real en producción es desconocido.
- Las etiquetas de entrenamiento son claves de respuestas reconstruidas a partir de puntuaciones de mineros de referencia, no anotaciones humanas verificadas; esto puede propagar sesgos y errores de esos mineros.
- El conjunto de entrenamiento es muy pequeño y sesgado hacia las pruebas públicas de Score hasta el bloque 9432300; la generalización a imágenes fuera de esa distribución es dudosa.
- Las capas batch-norm se mantuvieron congeladas durante el fine-tune, lo que limita la adaptación de la normalización a la nueva distribución de datos.
- Riesgo de alucinación en sentido figurado: el modelo puede producir detecciones falsas positivas o cajas mal localizadas, especialmente en clases poco representadas como "mould" o "stain".
- Licencia AGPL-3.0: cualquier uso en red o servicio comercial obliga a liberar el código derivado bajo la misma licencia; es una restricción relevante para producción propietaria.
- El modelo no incluye NMS en el grafo ONNX; quien lo despliegue debe implementar el posprocesado correctamente o los resultados serán incorrectos.
- No soporta texto, audio ni tareas multimodales; es exclusivamente un detector visual de cinco clases.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ninja990621/ScoreVision
- Modelo base: https://huggingface.co/crimedetector/room-dirtinessR
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Ultralytics (YOLO11): no disponible en la información proporcionada
- Score / SN44: no disponible en la información proporcionada (el elemento se referencia como `manako/Detect-room-dirtiness-detection`)
