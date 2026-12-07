# Roberto2799/yolo11n-rubiks-cube

## Resumen

YOLO11n-rubiks-cube es un modelo de deteccion de objetos derivado de YOLO11n de Ultralytics, ajustado mediante fine-tuning para detectar cubos de Rubik en imagenes. Lo desarrolla el usuario Roberto2799 y se publica en Hugging Face bajo licencia AGPL-3.0. El modelo parte de los pesos preentrenados en COCO y reutiliza el espacio de clases existente: la clase 78 (hair drier) se reasigna a rubiks_cube, mientras que la clase 32 (sports ball) se refuerza con imagenes reales de bolas. No se anade ninguna clase nueva, de modo que el formato de salida (80 clases) permanece intacto.

La estrategia de entrenamiento congela el backbone y el neck (freeze=23) y entrena unicamente la cabeza Detect, con 13.866 imagenes de las cuales 12.000 son de replay de COCO train2017 y 1.866 corresponden a cubos y bolas. Los pseudo-etiquetas se generan con yolo11m a confianza 0,5. El resultado es un modelo muy ligero (variante n de YOLO11) pensado para robótica y vision embebida, con un rendimiento en deteccion de cubo que pasa de valores practicamente nulos en el modelo base a mAP50 en torno a 0,85 en los conjuntos de prueba.

Es relevante porque demuestra una tecnica de bajo coste (reutilizar un slot de clase COCO y entrenar solo la cabeza) para adaptar un detector generico a un objeto especifico sin reentrenar toda la red. No obstante, el propio autor advierte que el rendimiento en uso real con webcam es muy inferior al de los conjuntos de prueba, lo que limita su uso en produccion sin trabajo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (CNN de deteccion de objetos en una etapa, variante nano) |
| Parametros totales | no disponible (variante n de YOLO11; el modelo card no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuye el peso .pt en FP32/FP16 segun Ultralytics; no se documentan exportaciones cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision); la model card esta en portugues |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (PyTorch, libreria Ultralytics) |

## Arquitectura y entrenamiento

El modelo es una red YOLO11 en su variante nano, una arquitectura CNN de deteccion en una sola etapa que predice cajas y clases directamente. Se parte de los pesos preentrenados en COCO de Ultralytics/YOLO11 y se aplica fine-tuning con el backbone y el neck congelados (freeze=23), de forma que solo se actualiza la cabeza Detect. La salida mantiene las 80 clases de COCO, pero la clase 78 se reasigna de hair drier a rubiks_cube y la clase 32 (sports ball) se refuerza con imagenes reales de bolas.

El conjunto de entrenamiento tiene 13.866 imagenes: 12.000 de COCO train2017 como replay para mitigar el olvido catastrofico y 1.866 de cubos y bolas. Las etiquetas de las imagenes nuevas son pseudo-etiquetas generadas con yolo11m a confianza mayor o igual a 0,5. El entrenamiento se realizo durante 40 epocas con imgsz=640, batch=32, optimizador AdamW con lr0=0,000119, close_mosaic=10 y seed=0, en una unica GPU T4. El peso distribuido tiene SHA-256 7a3f3ce44a60f2dd39bfb286fe311b6e77e014d32dc2294d206fe5ddee9d6e52.

## Capacidades

- Deteccion de objetos en imagenes y video, con salida de cajas delimitadoras y clases sobre las 80 clases de COCO.
- Deteccion especifica de cubos de Rubik mediante la clase 78 reasignada.
- Deteccion reforzada de bolas (sports ball) gracias al reentrenamiento con imagenes reales.
- Inferencia en tiempo real sobre fuentes de video (webcam, streams) mediante la API de Ultralytics.
- Integracion con el ecosistema Ultralytics (predict, export, validacion).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente un modelo de vision.

## Casos de uso

- Robotica de manipulacion de cubos de Rubik: el modelo puede localizar el cubo en la escena para que un brazo robotico lo agarre; la variante nano es adecuada por su bajo coste computacional en hardware embebido.
- Vision para camaras OAK-D y dispositivos de borde: aunque el autor indica que aun no se ha exportado ni probado en OAK-D, el tamano nano lo hace candidato para despliegue en dispositivos con recursos limitados.
- Deteccion de bolas en entornos deportivos o ludicos: la clase sports ball reforzada permite localizar pelotas en tiempo real con una mAP50 de 0,78 en el conjunto de prueba de Open Images.
- Prototipado rapido de deteccion de objetos especificos: sirve como ejemplo de la tecnica de reasignar un slot de clase COCO y entrenar solo la cabeza, replicable para otros objetos.
- Monitorizacion de escenas con cubos de Rubik en demostraciones o instalaciones interactivas, aprovechando la inferencia en video de Ultralytics.
- Base para experimentos academicos sobre olvido catastrofico: el uso de replay de COCO permite estudiar el equilibrio entre especializacion y retencion de clases originales.
- No se recomienda para produccion con camara real sin reentrenamiento adicional, dado el bajo porcentaje de deteccion en webcam reportado por el autor.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en la misma GPU T4 con batch 32.

| Conjunto | Imagenes | Metrica | yolo11n | Este modelo |
|---|---|---|---|---|
| COCO val2017, 79 clases | 5.000 | mAP50-95 | 0,395 | 0,387 |
| Cubo, test ai-minor | 34 | mAP50 | 0,023 | 0,866 |
| Cubo, test Ziad | 53 | mAP50 | 0,000 | 0,865 |
| Cubo, test Ayush | 65 | mAP50 | 0,109 | 0,844 |
| Bola, test Open Images | 80 | mAP50 | 0,638 | 0,780 |

En el modelo base yolo11n la clase 78 sigue siendo hair drier, por lo que sus valores en cubo solo sirven como referencia inferior. El autor advierte que los conjuntos de prueba de cubo son pequenos y que la configuracion se eligio tras el fallo de otra (freeze=11) en el mismo test, por lo que los numeros pueden ser optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por ser una variante nano de YOLO11, el consumo es bajo y cabe holgadamente en GPU de consumo, aunque no se publica una cifra concreta.
- GPU recomendadas: el entrenamiento se realizo en una unica T4; para inferencia es suficiente con GPU de gama media o incluso CPU.
- Cabe en GPU de consumo: si, por el tamano reducido de la variante nano, aunque no se documentan requisitos exactos.
- Opciones de despliegue: libreria Ultralytics (PyTorch), con posibilidad de exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, etc.), aunque el autor no documenta exportaciones realizadas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP en cubo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11n-rubiks-cube (este) | variante n, no disponible | no aplica | 0,844-0,866 (mAP50 en tests) | AGPL-3.0 | Hugging Face |
| Ultralytics YOLO11n (base) | variante n | no aplica | 0,000-0,109 (mAP50 en tests) | AGPL-3.0 | Ultralytics |
| yolo11m (usado para pseudo-etiquetas) | variante m, no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |

La comparativa con otros detectores especializados en cubos de Rubik no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- En uso real con webcam, el modelo detecto el cubo en solo el 6% de los fotogramas a 0,5 m y en el 41% a 1 m, muy por debajo de los resultados de los conjuntos de prueba.
- Los conjuntos de prueba de cubo son pequenos (34, 53 y 65 imagenes) y la configuracion se selecciono tras el fallo de otra, por lo que las metricas pueden estar sesgadas al alza.
- En el test Ayush, la persona y el entorno son los mismos que en el entrenamiento, lo que favorece artificialmente el resultado.
- La clase hair drier deja de existir en el modelo, lo que rompe la compatibilidad semantica con el esquema COCO original.
- El modelo aun no se ha exportado ni probado en la camara OAK-D.
- Riesgo de olvido catastrofico mitigado pero no eliminado: la mAP50-95 en COCO val2017 baja ligeramente de 0,395 a 0,387.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso comercial y de red; revisar antes de integrar en productos propietarios.
- Las imagenes de entrenamiento no se distribuyen con el modelo, solo los pesos.
- No es un modelo de lenguaje: no dispone de capacidades de texto, razonamiento ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Roberto2799/yolo11n-rubiks-cube
- Ultralytics YOLO11 (repositorio): https://github.com/ultralytics/ultralytics
- COCO 2017: https://cocodataset.org
- Dataset ai-minor/rubiks-cube-detector v4: https://universe.roboflow.com/ai-minor/rubiks-cube-detector
- Dataset cube-tracker-nihd1: https://universe.roboflow.com/ziads-workspace-2sz5p/cube-tracker-nihd1
- Dataset rubiks-cube-detection-crwey: https://universe.roboflow.com/ayush-anand-6nghe/rubiks-cube-detection-crwey
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
