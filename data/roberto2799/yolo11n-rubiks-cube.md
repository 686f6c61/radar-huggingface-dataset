# Roberto2799/yolo11n-rubiks-cube

## Resumen

YOLO11n-rubiks-cube es un ajuste fino (fine-tuning) del detector de objetos YOLO11n de Ultralytics, publicado por el usuario Roberto2799 en Hugging Face. El modelo parte de los pesos preentrenados en COCO y se especializa en la detección de cubos de Rubik reutilizando una ranura de clase existente: la clase 78 (`hair drier`) pasa a denominarse `rubiks_cube`, de modo que la salida mantiene el formato estándar de 80 clases de COCO. Adicionalmente, la clase 32 (`sports ball`) se refuerza con imágenes de bolas reales.

El objetivo declarado es su uso en robótica: el autor lo integra en un robot TurtleBot 4 con cámara OAK-D, donde el modelo se ejecuta como blob RVC2 sobre la propia cámara. Se distribuyen dos checkpoints con estrategias de congelación distintas (`fase1_ep30.pt` y `versao2_final_ep40.pt`), junto con sus conversiones a `.blob` y ficheros de configuración del driver.

La relevancia es acotada y muy específica: no es un modelo de lenguaje ni un modelo generalista, sino un detector de una sola tarea pensado para percepción robótica de bajo coste. Su interés está en el enfoque de reciclaje de una clase COCO para evitar reentrenar la cabeza completa y en la comparación honesta de resultados que ofrece la model card, incluyendo las limitaciones en condiciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa, backbone CNN + neck + cabeza Detect |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640x640) |
| Tipos de cuantizacion | no disponible para pesos `.pt`; conversión a blob RVC2 para OAK-D (6 shaves, entrada 640) |
| Idiomas soportados | no aplica; la etiqueta de idioma del repo es `pt` |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch/Ultralytics) y `.blob` (RVC2 para OAK-D) |

## Arquitectura y entrenamiento

El modelo es un YOLO11n, la variante nano de la familia YOLO11 de Ultralytics: un detector de objetos de una etapa con backbone convolucional, neck de agregación de características y cabeza `Detect` que produce predicciones de cajas y clases. La salida conserva las 80 clases de COCO, con la clase 78 renombrada a `rubiks_cube` y la clase 32 reforzada con bolas reales.

El entrenamiento se realizó sobre 13.866 imágenes: 12.000 de COCO train2017 como replay para mitigar el olvido catastrófico y 1.866 de cubos y bolas. Las imágenes de cubos y bolas se anotaron con pseudo-etiquetas generadas por `yolo11m` con umbral de confianza ≥ 0,5. Se entrenaron 40 épocas con `imgsz=640`, `batch=32`, optimizador AdamW con `lr0=0.000119`, `close_mosaic=10` y `seed=0`, en una única GPU T4. Los dos checkpoints difieren en la profundidad del congelamiento: `fase1_ep30.pt` congela el backbone (`freeze=11`, entrena neck y cabeza) y se selecciona en la época 30; `versao2_final_ep40.pt` congela todo salvo la cabeza `Detect` (`freeze=23`) y se selecciona en la época 40.

## Capacidades

- Detección de objetos en imágenes y vídeo con el pipeline estándar de Ultralytics (`YOLO(...).predict(...)`).
- Detección específica de cubos de Rubik en la clase 78, reutilizando el índice de COCO.
- Detección de bolas (clase 32) reforzada con imágenes reales.
- Mantenimiento parcial del resto de clases de COCO gracias al replay con 12.000 imágenes de train2017.
- Ejecución en cámara inteligente OAK-D mediante blobs RVC2 incluidos en la carpeta `oakd/`.
- Inferencia en tiempo real desde webcam (`source=0`) o flujo de vídeo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente un detector visual.

## Casos de uso

- Percepción en robot móvil para manipulación de cubos de Rubik: el checkpoint `fase1_ep30.pt` se ejecuta en la OAK-D del TurtleBot 4 y permite localizar el cubo en el suelo para que el brazo o la base se aproxime; el autor reporta detecciones en el 21-39 % de los fotogramas en una escena de prueba real.
- Detección en el borde (edge) sin GPU dedicada: al convertirse a blob RVC2 y ejecutarse en los 6 shaves de la OAK-D, libera la CPU/Raspberry del robot y reduce latencia y consumo.
- Prototipos de robótica educativa con TurtleBot 4: el formato de salida COCO estándar y los ficheros `.json` de configuración del driver simplifican la integración con el stack existente.
- Seguimiento de objetos en vídeo de webcam: con `YOLO(peso).predict(source=0, show=True)` se obtiene detección en directo de cubos, botellas, peluches y bolas, útil para demos y validación rápida.
- Benchmarking de estrategias de fine-tuning: los dos checkpoints (freeze=11 frente a freeze=23) permiten comparar el compromiso entre especialización en el objeto nuevo y retención de las clases COCO originales.
- Detección de bolas en entornos controlados: la clase 32 reforzada alcanza mAP50 de 0,813 en el test de Open Images, adecuada para tareas lúdicas o de seguimiento de pelotas.
- Filtro de presencia de cubo en un pipeline mayor: usar el modelo como etapa de gatillo (¿hay cubo en escena?) antes de invocar un modelo más costoso de segmentación o estimación de pose.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todos medidos en la misma GPU T4 con batch 32.

| Conjunto | Imágenes | Métrica | yolo11n base | fase1_ep30 | versao2_final_ep40 |
|---|---|---|---|---|---|
| COCO val2017, 79 clases | 5.000 | mAP50-95 | 0,395 | 0,371 | 0,387 |
| Cubo, test ai-minor | 34 | mAP50 | 0,023 | 0,916 | 0,866 |
| Cubo, test Ziad | 53 | mAP50 | 0,000 | 0,937 | 0,865 |
| Cubo, test Ayush | 65 | mAP50 | 0,109 | 1,000 | 0,844 |
| Bola, test Open Images | 80 | mAP50 | 0,638 | 0,813 | 0,780 |

Detección en webcam con objetos reales (porcentaje de fotogramas con detección sobre 1.145 fotogramas):

| Objeto | fase1_ep30 | versao2_final_ep40 |
|---|---|---|
| Cubo | 59 % | 22 % |
| Botella | 79 % | 78 % |
| Peluche | 61 % | 60 % |
| Bola | 45 % | 51 % |

En la escena de prueba real sobre el robot (botellas y cubo en el suelo), `fase1_ep30` detectó el cubo en el 21-39 % de los fotogramas y `versao2_final_ep40` no lo detectó.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de la variante nano de YOLO11, es un modelo muy ligero que cabe con holgura en GPU de consumo, aunque la model card no publica cifras de memoria.
- GPU utilizada en entrenamiento y evaluación: una NVIDIA T4.
- GPU recomendadas: cualquier GPU con soporte CUDA (T4, A100, H100, RTX 4090) para inferencia en servidor; también CPU para inferencia a baja frecuencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna, dado que es la variante nano; sin cifra oficial de VRAM.
- Despliegue: Ultralytics (`ultralytics==8.4.228`), descarga vía `huggingface_hub`, y ejecución en OAK-D mediante blobs RVC2 en la carpeta `oakd/`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector visual).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO11n-rubiks-cube (`fase1_ep30`) | YOLO11n fine-tuned | no disponible | imagen 640x640 | mAP50 cubo 0,916-1,000 en tests pequeños; 59 % de fotogramas en webcam | AGPL-3.0 | Hugging Face |
| YOLO11n base (Ultralytics) | YOLO11n | no disponible | imagen 640x640 | mAP50-95 COCO 0,395; mAP50 cubo 0,000-0,109 | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLO11m (usado para pseudo-etiquetado) | YOLO11m | no disponible | imagen 640x640 | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Detector de cubo de Roboflow (ai-minor, Ziad, Ayush) | no disponible | no disponible | no disponible | no disponible | CC BY 4.0 (anotaciones) | Roboflow Universe |

La comparación más directa es contra el YOLO11n base: el fine-tuning sacrifica 2,4 puntos de mAP50-95 en COCO (de 0,395 a 0,371 en `fase1_ep30`) a cambio de pasar de prácticamente 0 a valores de 0,9 en mAP50 sobre cubos en los tests pequeños. No se dispone de datos de otros detectores especializados en cubos de Rubik para una comparación cuantitativa.

## Limitaciones y advertencias

- `fase1_ep30` no cumple el objetivo definido para COCO (mAP50-95 ≥ 0,380): pierde 2,4 puntos respecto al YOLO11n base.
- En uso real el rendimiento es muy inferior al de los tests de cubo y varía con la distancia, la cara visible y la escena; en la prueba en el robot la detección cayó al 21-39 % de fotogramas.
- Los conjuntos de test de cubo son pequeños (34, 53 y 65 imágenes) y las configuraciones y épocas se eligieron mirando esos mismos tests, por lo que los números pueden estar optimistas.
- En el test Ayush la persona y el entorno son los mismos que en entrenamiento, lo que infla el resultado (mAP50 de 1,000).
- La clase `hair drier` deja de existir en la salida; cualquier pipeline que dependa de esa clase se rompe.
- Los tests con objetos reales cubren muy pocos entornos.
- Las imágenes de entrenamiento no se distribuyen con el modelo; solo se publican los pesos.
- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede obligar a liberar el código derivado; conviene revisar las implicaciones antes de producción.
- Riesgo de falsos positivos y de alucinación visual (detecciones espurias) no cuantificado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Roberto2799/yolo11n-rubiks-cube
- Ultralytics YOLO11 (repositorio): https://github.com/ultralytics/ultralytics
- COCO 2017: https://cocodataset.org
- Dataset ai-minor/rubiks-cube-detector (Roboflow): https://universe.roboflow.com/ai-minor/rubiks-cube-detector
- Dataset ziad cube-tracker (Roboflow): https://universe.roboflow.com/ziads-workspace-2sz5p/cube-tracker-nihd1
- Dataset ayush rubiks-cube-detection (Roboflow): https://universe.roboflow.com/ayush-anand-6nghe/rubiks-cube-detection-crwey
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
