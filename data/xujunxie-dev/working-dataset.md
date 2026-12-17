# XujunXie-dev/WorkIng-Dataset

## Resumen

WorkIng-Dataset es el repositorio de checkpoints base (baselines) asociados al benchmark WorkIng, un conjunto de datos real y sintetico de zonas de obra en autopistas para navegacion autonoma, presentado en el articulo arXiv:2610.41772 (aceptado en WACV 2027). Lo publica XujunXie-dev y el codigo y los datos acompanan al proyecto del grupo Computer Vision and Imaging (cvims). No es un modelo de lenguaje: es un paquete de pesos preentrenados de vision por computador para deteccion 3D de objetos y segmentacion de instancias en escenarios de obra vial.

El repositorio incluye seis checkpoints de deteccion 3D en formato estilo nuScenes (CenterPoint con LiDAR, BEVFusion con LiDAR y camara, y PETR solo con camara), cada uno con variantes de dia y noche, y dos checkpoints de segmentacion 2D de instancias (Mask R-CNN R50-FPN en MMDetection y MaskDINO Swin-L en Detectron2). Su relevancia radica en que proporciona puntos de partida reproducibles para investigacion en conduccion autonoma en zonas de obra, un dominio poco cubierto por los benchmarks habituales como nuScenes o Waymo.

El repositorio ocupa 2,1 GB y se distribuye bajo licencia MIT para los pesos y CC0 1.0 para el conjunto de datos. La libreria declarada es mmdetection3d y el pipeline es object-detection.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: CenterPoint (LiDAR, voxel 0.075), BEVFusion (LiDAR + camara), PETR (camara, VoVNet, 960x384), Mask R-CNN R50-FPN, MaskDINO Swin-L |
| Parametros totales | No disponible (no se reportan recuentos de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | MIT (pesos y codigo); dataset CC0 1.0 |
| Formato de pesos | Checkpoints PyTorch (.pth) para MMDetection3D, MMDetection y Detectron2 |

## Arquitectura y entrenamiento

Los modelos de deteccion 3D siguen tres enfoques distintos. CenterPoint emplea una representacion en voxeles de 0,075 m sobre nubes de puntos LiDAR con backbone SECOND y FPN, y deteccion de centros en el plano bird's-eye view. BEVFusion fusiona LiDAR y camara en un espacio BEV compartido, tambien con voxel de 0,075 m y backbone SECOND/FPN. PETR proyecta caracteristicas de imagen de un backbone VoVNet a un espacio 3D mediante rayos de camara, sin LiDAR. Cada familia se entrena por separado para los splits de dia y noche del dataset WorkIng, en formato nuScenes.

Los modelos 2D son Mask R-CNN con backbone ResNet-50 y FPN (MMDetection) y MaskDINO con backbone Swin-L (Detectron2), este ultimo ajustado fino desde el checkpoint oficial de MaskDINO Swin-L entrenado en COCO. El entrenamiento se realizo sobre el dataset WorkIng, que combina datos reales y sinteticos de zonas de obra en autopista; no se detallan en la informacion disponible el numero de imagenes, el volumen de tokens o la composicion exacta del dataset. Los checkpoints publicados corresponden a la mejor epoca segun la metrica NDS de WorkIng (epocas 24, 12, 9, 93 y 66 segun el modelo) o a epocas finales en los modelos 2D.

## Capacidades

- Deteccion 3D de objetos en escenarios de obra vial a partir de LiDAR (CenterPoint), LiDAR + camara (BEVFusion) o solo camara (PETR).
- Segmentacion de instancias 2D en imagenes de obras viales (Mask R-CNN y MaskDINO).
- Operacion diferenciada en condiciones de dia y noche, con checkpoints especificos por split.
- Evaluacion con la metrica NDS del formato nuScenes adaptada al dataset WorkIng (clase y metrica `NuScenesWorkIng`).
- Integracion con los ecosistemas MMDetection3D, MMDetection y Detectron2.
- No dispone de capacidades de lenguaje, tool calling, agentes ni procesamiento multimodal generativo.

## Casos de uso

- Investigacion en conduccion autonoma: punto de partida reproducible para comparar metodos de deteccion 3D en zonas de obra, usando los checkpoints de CenterPoint, BEVFusion y PETR como baseline frente a nuevos modelos.
- Percepcion LiDAR en vehiculos de obra o flotas industriales: CenterPoint ofrece deteccion 3D robusta con un unico sensor LiDAR, adecuado para entornos donde la camara tiene poca visibilidad.
- Fusion sensorial para ADAS: BEVFusion combina LiDAR y camara para mejorar la deteccion en condiciones de iluminacion variable, con checkpoints separados para dia y noche.
- Percepcion basada solo en camara: PETR permite deteccion 3D con un coste de sensores menor, util en vehiculos o robots con presupuesto de hardware reducido.
- Segmentacion de zonas de obra en imagenes: Mask R-CNN R50-FPN y MaskDINO Swin-L permiten delimitar instancias de conos, barreras y senalizacion en imagenes de carretera para analisis de seguridad vial o auditoria de infraestructuras.
- Generacion de datasets sinteticos y aumentacion: los modelos pueden emplearse para preetiquetar imagenes o nubes de puntos en pipelines de anotacion semi-automatica de nuevos datos de obra.
- Monitorizacion de carreteras con camaras fijas: la segmentacion 2D de MaskDINO puede aplicarse a imagenes de trafico para detectar y clasificar elementos de obra en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub del proyecto para consultar los resultados de todos los modelos, pero las cifras concretas (NDS, mAP, AP de mascara) no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, los modelos de deteccion 3D con voxel 0,075 m y backbone SECOND/FPN suelen requerir entre 4 y 8 GB de VRAM en inferencia; PETR con VoVNet a 960x384 y MaskDINO Swin-L son mas exigentes, tipicamente 8-16 GB.
- GPU recomendadas: no se especifican en la informacion. Por el tipo de modelos, se espera que funcionen en GPUs de datacenter (A100, H100) y en GPUs consumer de gama alta (RTX 3090, RTX 4090) para inferencia; el entrenamiento completo probablemente requiera GPUs de datacenter.
- Compatibilidad con GPU consumer: probable en inferencia para CenterPoint y Mask R-CNN R50-FPN; PETR y MaskDINO Swin-L pueden requerir reducir el batch o la resolucion.
- Opciones de despliegue: MMDetection3D (`tools/test.py`), MMDetection y Detectron2 (`train_net.py --eval-only`); no se mencionan exportaciones a TensorRT, ONNX ni otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Sensores | Licencia | Disponibilidad |
|---|---|---|---|---|
| WorkIng CenterPoint | Deteccion 3D | LiDAR | MIT | Checkpoint publico en este repo |
| WorkIng BEVFusion | Deteccion 3D | LiDAR + camara | MIT | Checkpoint publico en este repo |
| WorkIng PETR | Deteccion 3D | Camara | MIT | Checkpoint publico en este repo |
| WorkIng Mask R-CNN R50-FPN | Segmentacion 2D | Camara | MIT | Checkpoint publico en este repo |
| WorkIng MaskDINO Swin-L | Segmentacion 2D | Camara | MIT | Checkpoint publico en este repo |

No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoria en la informacion proporcionada. Como alternativas conceptuales del mismo dominio cabria citar los baselines oficiales de nuScenes (CenterPoint, BEVFusion, PETR) y los checkpoints COCO de Mask R-CNN y MaskDINO, pero no se aportan cifras comparativas.

## Limitaciones y advertencias

- Los modelos estan especializados en el dominio de zonas de obra en autopista; su rendimiento fuera de ese dominio (trafico urbano general, otras clases de objetos) no esta garantizado.
- Los checkpoints de dia y noche son independientes: es necesario seleccionar el adecuado segun las condiciones de iluminacion o combinar ambos en un pipeline.
- Los modelos 2D (Mask R-CNN, MaskDINO) no proporcionan profundidad ni posicion 3D; para localizacion espacial hay que usar los modelos 3D.
- El codigo de evaluacion depende de codigo personalizado del repositorio WorkIng (`NuScenesWorkIng`, `projects.BEVFusion`, `projects.PETR`, registro `roadwork_gps_*`), por lo que no funcionan con un checkout estandar de MMDetection3D sin esas modificaciones.
- Los configs esperan los datos en rutas concretas (`data/nuscenes-working/{day,night}/` y `data/roadwork-dataset/`), lo que anade friccion al despliegue.
- No se reportan sesgos, tasas de alucinacion ni metricas de robustez en la informacion disponible.
- La licencia MIT permite uso comercial de los pesos; el dataset WorkIng es CC0 1.0. Debe verificarse la licencia de los checkpoints base de los que derivan (por ejemplo, MaskDINO Swin-L COCO) si se redistribuyen.
- El articulo esta aceptado en WACV 2027 y el identificador arXiv (2610.41772) corresponde a una fecha futura respecto a la informacion habitual; conviene verificar la version final del paper antes de citarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XujunXie-dev/WorkIng-Dataset
- Codigo: https://github.com/cvims/WorkIng
- Paper: https://arxiv.org/abs/2610.41772
- Dataset: https://doi.org/10.7910/DVN/PD1SGT
- Licencia del codigo: https://github.com/cvims/WorkIng/blob/main/LICENSE
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
