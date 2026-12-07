# XinchengTan/nsdl-detector-locus34

## Resumen

NSDL detector (LOCUS, 34 clases) es un modelo de deteccion de objetos basado en YOLO26-L, desarrollado por Xincheng Tan, Ke Wang, Yining Di y Minfeng Zhu como componente perceptual del sistema NSDL (Neuro-Symbolic Division of Labor for Multi-Robot Task Planning), presentado en el paper arXiv:2611.16671. El modelo actua como el detector invocado por la herramienta `detect` dentro del pipeline de planificacion de tareas multi-robot, y su funcion es convertir observaciones visuales en simbolos utilizables por el planificador neuro-simbolico.

Se trata de un fine-tuning de YOLO26-L (Ultralytics 8.4.33, licencia AGPL-3.0) inicializado desde pesos COCO y ajustado exclusivamente sobre el split de entrenamiento de VIKI-L2 (900 imagenes) y el split de entrenamiento de LOCUS (6300 renders). No se utilizo ninguna imagen de evaluacion durante el entrenamiento. El modelo final es el EMA usado para evaluacion, con el estado del optimizador y las rutas de entrenamiento eliminados.

El modelo cubre 34 clases que combinan agentes roboticos (fetch, stompy, unitree_h1, panda, unitree_go2, anymal_c) y objetos manipulables de cocina y hogar (manzana, plato, cuchillo, nevera, etc.). Es relevante para investigadores que replican el sistema NSDL o que necesitan un detector de objetos especifico para entornos de manipulacion robotica con estas clases concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-L (Ultralytics 8.4.33), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (53 163 010 bytes) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 en su variante L (large), una arquitectura de deteccion de objetos de una sola etapa de la familia Ultralytics. Se inicializo desde pesos preentrenados en COCO y se ajusto sobre dos conjuntos de datos: el split de entrenamiento de VIKI-L2 (900 imagenes) y el split de entrenamiento de LOCUS (6300 renders), sin incluir imagenes de evaluacion en el entrenamiento. El checkpoint publicado corresponde al promedio exponencial de pesos (EMA) utilizado para evaluacion, con el estado del optimizador y las rutas de entrenamiento eliminados del fichero.

No se dispone de informacion sobre el numero total de tokens, la composicion detallada del dataset mas alla de los tamanos indicados, ni sobre el uso de tecnicas de refuerzo o preferencias (no aplicables a un detector de objetos). La innovacion principal no reside en la arquitectura sino en su integracion como modulo perceptual dentro de un planificador neuro-simbolico multi-robot.

## Capacidades

- Deteccion de objetos en imagenes con 34 clases especificas de entornos de robotica y manipulacion.
- Clases de agentes roboticos: fetch, stompy, unitree_h1, panda, unitree_go2, anymal_c.
- Clases de objetos de cocina y hogar: apple, banana, bowl, bread, cabinet, knife, peach, pear, plate, sink, table, toaster, tomato, wooden_cutting_board, bottle, cardboardbox, cup, drawer, fork, fridge, kettle, meat, oven, pizza, pumpkin, scissors, spoon, wine.
- Integracion como herramienta `detect` en el pipeline de planificacion de tareas NSDL.
- Configuracion de inferencia recomendada por el autor: imgsz 960, conf 0.25, IoU 0.70, max_det 64.
- No soporta tool calling, agentes conversacionales, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente visual de deteccion.

## Casos de uso

- Replicacion del sistema NSDL: el modelo se coloca en `checkpoints/yolo26l_locus_full34_v1.pt` dentro del repositorio de codigo y se usa como detector `detect` para reproducir las tablas II y III y la figura 3 del paper.
- Planificacion de tareas multi-robot: el detector convierte la escena observada en un conjunto de simbolos (agentes y objetos) que el planificador neuro-simbolico utiliza para asignar tareas a distintos robots.
- Manipulacion robotica en entornos de cocina: deteccion de objetos como cuchillo, tabla de cortar, nevera o plato para tareas de preparacion de alimentos.
- Investigacion en percepcion para robotica: punto de partida para fine-tuning sobre nuevas clases o entornos con datasets propios.
- Evaluacion comparativa de detectores en dominios especificos: sirve como baseline YOLO26-L ajustado a un dominio concreto frente a otros detectores.
- Docencia y prototipado: al ser un checkpoint de ~53 MB, es ligero para experimentar en entornos academicos con recursos limitados.
- Integracion en pipelines de percepcion robotica que requieran las 34 clases definidas, con la configuracion de inferencia indicada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como mAP, precision o recall para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa ~53 MB, por lo que la huella de memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Por el tamano del modelo y la resolucion de entrada (960 px), es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores; para mayor throughput se puede usar A100 o H100.
- Cabe en GPU de consumo: si, dado el tamano del checkpoint y la naturaleza de YOLO26-L.
- Opciones de despliegue: Ultralytics (libreria `ultralytics`), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, etc.) no confirmada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NSDL detector (LOCUS, 34 clases) | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face |
| YOLO26-L (COCO) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics |
| Otros detectores de la familia YOLO | no disponible | no aplica | no disponible | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre VIKI-L2 (900 imagenes) y LOCUS (6300 renders); la generalizacion a otros dominios visuales no esta garantizada.
- Solo detecta las 34 clases definidas; cualquier objeto fuera de esa lista no sera reconocido.
- No se han publicado metricas de evaluacion, por lo que el rendimiento real en produccion es desconocido.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente; revisar implicaciones antes de desplegar.
- Derivado de Ultralytics YOLO26, por lo que hereda las restricciones de licencia de esta familia.
- Riesgo de falsos positivos y negativos inherente a los detectores de una etapa, agravado por el tamano reducido del dataset de ajuste.
- No dispone de capacidades de texto, razonamiento ni multilingues; su uso esta limitado a deteccion visual.
- El checkpoint es el EMA de evaluacion; no incluye estado del optimizador, por lo que no es directamente reanudable para entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XinchengTan/nsdl-detector-locus34
- Paper arXiv: https://arxiv.org/abs/2611.16671
- Codigo del proyecto: https://github.com/Xincheng-Tan/NSDL
- Ultralytics (framework base): https://github.com/ultralytics/ultralytics
