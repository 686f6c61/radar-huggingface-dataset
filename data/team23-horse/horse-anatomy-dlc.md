# team23-horse/horse-anatomy-dlc

## Resumen

horse-anatomy-dlc es un repositorio de modelos de estimacion de pose (keypoint detection) para caballos vistos de perfil, desarrollado por el equipo 23 para el proyecto *Rozpoznávanie anatómie koňa na videu* de la FEI TUKE. El repositorio agrupa tres modelos principales —dos de DeepLabCut 3 (ResNet-50 y HRNet-w32) y un YOLO11n-pose de Ultralytics— que localizan 15 puntos anatomicos sobre una fotografia lateral del animal, mas un cuarto modelo (`coxae/`) especifico para localizar las tuberosidades coxales en vistas traseras.

El problema que resuelve es la anotacion automatica de anatomia equina, util para biomecanica, seguimiento de cojeras y analisis de movimiento. Su relevancia ahora es limitada: es un prototipo academico con solo 107 fotografias de entrenamiento procedentes de una unica localizacion, cero descargas y un error medio de 10,5-13,6 px sobre 21 imagenes de test. No es un modelo de lenguaje ni un transformer generativo, sino un conjunto de redes de vision (CNN y HRNet) para regresion de heatmaps y deteccion de keypoints.

La arquitectura combina DeepLabCut 3 sobre ResNet-50 (inicializado con pesos ImageNet) y HRNet-w32 (inicializado con el backbone SuperAnimal-Quadruped), junto con YOLO11n-pose entrenado a 512 px. El checkpoint de tuber coxae usa una CSPNeXt con salida de heatmap y visibilidad, acompanada de un detector YOLOX Tiny.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet-50, HRNet-w32) para DeepLabCut 3; YOLO11n-pose para deteccion de keypoints; CSPNeXt con heatmap y visibilidad para `coxae/`; YOLOX Tiny como detector de caja |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints PyTorch `.pt` y un `.onnx` para el detector YOLOX Tiny) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la model card esta en ingles) |
| Licencia | no disponible en los metadatos del repositorio; se advierte que Ultralytics (`ultralytics`), usado para YOLO, es AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`: `snapshot-best-*.pt`, `best.pt`, `coxae/last.pt`) y ONNX (`coxae/yolox_tiny.onnx`) |
| Tamano del repositorio | 0,5 GB |
| Entrada de imagen | 1020 px de ancho para DeepLabCut; 512 px para YOLO; crop 256x256 RGB para `coxae/` |
| Puntos anatomicos | 15 (`withers`, `shoulder_joint`, `elbow`, `carpus`, `front_fetlock`, `tuber_coxae`, `hip_joint`, `tuber_ischii`, `stifle`, `hock`, `hind_fetlock` y cuatro cascos) y 2 puntos extra en `coxae/` (izquierdo y derecho) |
| Pipeline en Hugging Face | keypoint-detection |

## Arquitectura y entrenamiento

Los dos modelos de DeepLabCut 3 se entrenaron durante 200 epocas sobre 107 fotografias de 4080x2296 reducidas a 1020 px (factor 0,25), con vista lateral de un unico caballo y particion 86/21 (entrenamiento/test). El modelo ResNet-50 partio de pesos ImageNet y el HRNet-w32 del backbone SuperAnimal-Quadruped. Cada carpeta incluye `pytorch_config.yaml` y un unico `snapshot-best-*.pt`. El mejor epoch se selecciono sobre las mismas fotos de test, por lo que las metricas son ligeramente optimistas.

El modelo YOLO (`yolo/best.pt`) es un YOLO11n-pose de Ultralytics inicializado con `yolo11n-pose.pt` (COCO-pose) y entrenado a 512 px. El modelo `coxae/` es una CSPNeXt con dos salidas de heatmap de 64x64 y dos logits de visibilidad, entrenada sobre un crop 256x256 cuadrado alrededor de la caja del caballo con relleno de 1,25, con umbrales de visibilidad 0,50 y de heatmap 0,45 guardados en `last.pt`. Se basa en Efrei-Horse y se ajusto fino sobre el dataset PFERD (puntos `L_Pelvis_1_25` y `R_Pelvis_1_25`), usando YOLOX Tiny (COCO) como detector de la caja del animal.

No consta uso de RLHF, DPO ni tecnicas de entrenamiento por refuerzo; se trata de supervision con anotaciones manuales de keypoints.

## Capacidades

- Estimacion de 15 keypoints anatomicos sobre fotografias laterales de caballo (articulaciones de la pata orientada a la camara y cascos etiquetados por lado anatomico).
- Tres variantes con compromisos distintos: ResNet-50 (10,5 px de error medio en test), HRNet-w32 (13,6 px) y YOLO11n-pose (mas robusto en fondos no vistos pero menos preciso: solo el 40 % de keypoints dentro del 10 % de la distancia witers-tuber_coxae, frente a ~83 % en DeepLabCut).
- Deteccion de la caja del caballo con YOLOX Tiny para alimentar el modelo `coxae/`.
- Localizacion de las tuberosidades coxales izquierda y derecha en vistas traseras, con salida de visibilidad por punto.
- Integracion programatica via API de DeepLabCut (`get_pose_inference_runner`) y `ultralytics` para la variante YOLO.
- No soporta generacion de texto, tool calling, agentes, vision generativa, audio ni capacidades multilingues, ya que no es un modelo de lenguage.

## Casos de uso

- Analisis biomecanico de caballos en parado: extraer las 15 coordenadas anatomica para calcular angulos articulares y asimetrias, gracias a las salidas `(15, 3)` con `x`, `y` y confianza del runner de DeepLabCut.
- Seguimiento de cojeras en clinica veterinaria: comparar posiciones de cascos y articulaciones entre sesiones para detectar cambios en la carga de peso, usando el modelo ResNet-50 cuando las imagenes son similares a las de entrenamiento (fondo controlado y perfil completo).
- Anotacion asistida de datasets: usar los modelos como pre-anotadores de keypoints en fotografia equina para acelerar el etiquetado manual posterior, aprovechando la salida de confianza por punto.
- Monitorizacion de conformacion y morfologia: medir proporciones (por ejemplo, distancia withers-tuber_coxae) en fotografias estandarizadas de campo, con la advertencia de que los modelos fallan fuera de las condiciones de entrenamiento.
- Inspeccion de la pelvis en vistas traseras: el modelo `coxae/` con YOLOX Tiny sirve para localizar las dos tuberosidades coxales y evaluar simetria de grupa en imagenes tomadas por detras.
- Integracion en pipeline de vision con ONNX: el detector `coxae/yolox_tiny.onnx` puede ejecutarse en entornos sin PyTorch para desplegar la fase de deteccion en produccion.
- Prototipado academico y docencia: servir de ejemplo reproducible de un pipeline DeepLabCut 3 + YOLO-pose para investigacion en vision animal, con codigo de inferencia incluido en la model card.

## Benchmarks y rendimiento

| Modelo | Error medio de keypoint en test (21 fotos, 1020 px) | Keypoints dentro del 10 % de withers-tuber_coxae | Robustez en fondos no vistos |
|---|---|---|---|
| `dlc-resnet/` (ResNet-50) | 10,5 px | ~83 % | Baja (encuentra pocos puntos) |
| `dlc-hrnet/` (HRNet-w32) | 13,6 px | no disponible | Media (encuentra mas que ResNet) |
| `yolo/` (YOLO11n-pose) | no disponible | 40 % | Alta (encuentra el caballo con mas fiabilidad) |
| `coxae/` (CSPNeXt) | no disponible (sin metricas de test publicadas) | no aplica | no disponible |

Nota: el mejor epoch se selecciono sobre las mismas 21 fotos de test, por lo que los valores de error son ligeramente optimistas. El error en las fotos originales de 4080 px es aproximadamente 4 veces mayor. El modelo YOLO puede haber visto alguna de estas fotos durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por los tamanos (ResNet-50, HRNet-w32, YOLO11n-pose y CSPNeXt con crop 256x256) cabe con holgura en GPUs consumer, pero no se publican cifras.
- GPU recomendadas: no disponibles; la model card incluye un ejemplo de ejecucion en `device="cpu"`, lo que indica que la inferencia es viable sin GPU.
- GPU consumer: no se especifica modelo concreto, pero los tamanos de red y resoluciones (1020 px, 512 px, 256 px) son compatibles con tarjetas consumer de gama media.
- Opciones de despliegue: DeepLabCut 3 con `deeplabcut.pose_estimation_pytorch` para los modelos DLC, `ultralytics` para YOLO11n-pose, PyTorch para `coxae/last.pt` y ONNX Runtime para `coxae/yolox_tiny.onnx`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| horse-anatomy-dlc (ResNet-50, DLC 3) | no disponible | 1020 px | 10,5 px de error medio | no disponible | Hugging Face, 0 descargas |
| horse-anatomy-dlc (HRNet-w32, DLC 3) | no disponible | 1020 px | 13,6 px de error medio | no disponible | Hugging Face, 0 descargas |
| horse-anatomy-dlc (YOLO11n-pose) | no disponible | 512 px | 40 % de keypoints en tolerancia del 10 % | no disponible (Ultralytics AGPL-3.0) | Hugging Face, 0 descargas |
| Efrei-Horse | no disponible | no disponible | no disponible | no disponible | GitHub (fuente del modelo `coxae/`) |

No se dispone de datos suficientes para comparar con otros modelos de keypoint detection equino como SuperAnimal-Quadruped o AP-10K, ya que no se han publicado metricas comparativas en la informacion disponible.

## Limitaciones y advertencias

- Entrenamiento con solo 107 fotos de una unica localizacion (misma pared, suelo y manejadores): el dominio de aplicacion es muy estrecho.
- Solo funciona bien con fotos similares a las de entrenamiento: vista lateral, caballo completo en el encuadre y buena resolucion.
- En fondos distintos, imagenes pequenas, vistas en angulo o caballos en movimiento (video), los modelos DeepLabCut encuentran pocos puntos; HRNet encuentra mas que ResNet y YOLO encuentra mas pero con menor precision.
- Las etiquetas izquierda/derecha de los cascos no son totalmente consistentes en los datos de entrenamiento, por lo que los modelos a veces intercambian cascos.
- El error en las fotos originales de 4080 px es aproximadamente 4 veces el reportado (que se mide a 1020 px).
- Las metricas de test estan sesgadas al alza porque el mejor epoch se eligio sobre las mismas 21 fotos de evaluacion.
- YOLO puede haber visto alguna de las fotos de test durante el entrenamiento.
- Uso de Ultralytics (AGPL-3.0) para la variante YOLO: implicaciones de licencia para uso comercial no aclaradas en el repositorio.
- En `coxae/`, cuando un lado esta oculto, la salida de visibilidad puede ser incorrecta; solo procesa un caballo por imagen (el de mayor puntuacion del detector).
- Licencia del repositorio no disponible en los metadatos: no se puede confirmar derecho de uso comercial ni de modificacion.

## Enlaces

- Hugging Face: https://huggingface.co/team23-horse/horse-anatomy-dlc
- Efrei-Horse (base del modelo `coxae/`): https://github.com/qdh-2002/Pose_Estimation_Horse
- Dataset PFERD: https://doi.org/10.7910/DVN/2EXONE
- YOLOX: https://github.com/Megvii-BaseDetection/YOLOX
- Ultralytics (dependencia AGPL-3.0 para la variante YOLO): https://github.com/ultralytics/ultralytics
