# tu-rbo/robosuite-gdrnpp-models

## Resumen

`tu-rbo/robosuite-gdrnpp-models` es un paquete de pesos de percepción para el benchmark de robótica `robosuite`, publicado por el usuario `tu-rbo`. Contiene un detector de objetos YOLOX-M entrenado para los 28 objetos de robosuite y doce redes GDRN (con backbone ConvNeXt-B) para estimación de pose 6D, una por cada objeto de once tareas del benchmark (Lift, Stack, PickPlace, Door, ToolHang, TwoArmHandover, PickPlaceSingle, PickPlaceMilk, PickPlaceBread, PickPlaceCereal, PickPlaceCan).

El paquete resuelve el problema de percepción del modo `--perception` de robosuite: detectar los objetos de la escena y estimar su pose 6D a partir de RGB-D, refinando la pose con alineamiento de profundidad e ICP. La versión v2 mejora únicamente el detector, entrenado sobre 119.000 imágenes sintéticas (50.000 renders path-traced de Blender, 2.000 escenas renderizadas en MuJoCo y 19.000 fotogramas de políticas scripted), y eleva la tasa de detección de objetos visibles del 58 % (v1) al 94 %.

Es relevante porque ofrece una percepción reproducible y ligada a una versión concreta del benchmark, con checksums SHA-256 y tamaños de objeto fijados, lo que permite comparar políticas de manipulación sin ambigüedad en la entrada visual. No es un modelo de lenguaje: es un conjunto de modelos de visión por computador para robótica, con 5,1 GB de pesos, mallas y datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-M (detección) + GDRN con backbone ConvNeXt-B (pose 6D por objeto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (checkpoints), mallas OBJ, datos en formato BOP |

## Arquitectura y entrenamiento

El paquete combina dos etapas. La primera es un detector YOLOX-M entrenado para los 28 objetos de robosuite sobre 119.000 imágenes sintéticas: 50.000 renders path-traced de Blender (4-8 objetos por escena, cámaras aleatorias sobre una mesa), las mismas 2.000 escenas renderizadas en MuJoCo con los modelos y texturas propios de robosuite, y 19.000 fotogramas de políticas scripted ejecutando las once tareas (cámaras agentview, wrist y aleatorias). La segunda etapa son doce redes GDRN independientes, una por objeto, con backbone ConvNeXt-B, entrenadas solo con los 50.000 renders de Blender de la versión v1.

La estimación de pose se refina con información de profundidad mediante alineamiento de profundidad e ICP. Cada red GDRN va acompañada del tamaño de objeto y del checksum de la malla con los que fue entrenada: el estimador rechaza un tamaño distinto y avisa si la malla ha cambiado. El paquete incluye además las mallas texturizadas (OBJ) de cada objeto, la lista de objetos con tamaños, simetrías y sistemas de referencia, y los datos de entrenamiento en formato BOP de GDRNPP.

## Capacidades

- Detección de objetos en imágenes RGB para los 28 objetos del benchmark robosuite.
- Estimación de pose 6D por objeto (posición y orientación) con redes GDRN dedicadas.
- Refinamiento de pose con profundidad (RGB-D) mediante alineamiento de profundidad e ICP.
- Integración con el modo `--perception gdrnpp_yolox` (detección propia) y `--perception gdrnpp` (cajas ground-truth) de robosuite.
- Descarga selectiva por tarea mediante `fetch_models.py --tasks`, con verificación de checksums SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se ha probado con imágenes reales; el entrenamiento es exclusivamente sintético.

## Casos de uso

- Evaluación de políticas de manipulación en robosuite: usar `--perception gdrnpp_yolox` para que el agente reciba detecciones y poses estimadas en lugar de ground-truth, midiendo la robustez de la política frente a errores de percepción realistas.
- Investigación en estimación de pose 6D: emplear las doce redes GDRN como línea base reproducible sobre objetos con geometría y texturas conocidas, con mallas y datos BOP incluidos.
- Generación de datos sintéticos para entrenamiento: reutilizar los 119.000 fotogramas y las escenas de MuJoCo/Blender como fuente de etiquetas de detección y pose para otros modelos.
- Reproducción de experimentos: los checksums de mallas y pesos y los tamaños de objeto fijados permiten replicar exactamente la configuración de percepción entre ejecuciones.
- Desarrollo de pipelines de percepción robótica: sustituir el detector o el estimador por alternativas y comparar contra esta línea base en las mismas escenas del benchmark.
- Docencia y proyectos de curso: el paquete es la percepción del repositorio `aicon-project` (rama `multitask-2d`, submódulo `perception/`), con descarga por tarea desde 0,5 GB, adecuado para entornos con recursos limitados.
- Análisis de fallos de percepción: estudiar los casos documentados (asa de puerta ocluida por el gripper, llave de trinquete con 4-11° de error, caja de cereales invertida, martillo con orientación a ~180°) para diseñar políticas tolerantes a error.

## Benchmarks y rendimiento

| Metrica | v2 | v1 |
|---|---|---|
| Detección de objetos visibles (467 vistas, tareas Lift, Stack, PickPlace, Door, ToolHang, TwoArmHandover) | 94 % | 58 % |
| Detección de cubos | todas las vistas | 6-14 % de las vistas |
| Error de pose (objetos claramente visibles, RGB-D con ruido tipo D435, cajas ground-truth) | 0,5-2,5 mm y 1-3° en la mayoría | igual que v2 (las GDRN no cambian) |

No se han publicado resultados de benchmarks adicionales (BOP, ADD-S, etc.) en la información disponible. Los errores crecen con oclusión del gripper (asa de puerta, decenas de mm), en la llave de trinquete (4-11°) y en objetos con ambigüedad geométrica (caja de cereales invertida, martillo a ~180°).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio completo ocupa 5,1 GB, pero la descarga por tarea es de 0,5 GB (un objeto) a 1,8 GB (cuatro objetos); el detector YOLOX-M y una red GDRN ConvNeXt-B por objeto se cargan por separado.
- GPU recomendadas: no disponible. Al ser modelos PyTorch de visión (YOLOX-M y ConvNeXt-B), son compatibles con GPU NVIDIA con CUDA; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible como dato explícito; el tamaño por tarea (0,5-1,8 GB en disco) sugiere que sí, pero no se confirma en la documentación.
- Opciones de despliegue: carga mediante el código y la configuración de GDRNPP (`gdrnpp_bop2022`) y el submódulo `perception/` del repositorio `aicon-project`; los archivos no están pensados para cargarse de forma aislada. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Objetos | Detección | Pose 6D | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `tu-rbo/robosuite-gdrnpp-models` (v2) | YOLOX-M + GDRN (ConvNeXt-B) | 28 (detector), 12 (pose) | 94 % de objetos visibles | 0,5-2,5 mm / 1-3° (visibles) | Apache-2.0 | Hugging Face, 5,1 GB |
| GDRNPP original (BOP2022) | GDRN | objetos de BOP | no incluido | referencia del método | Apache-2.0 | GitHub |
| YOLOX original | YOLOX-M | clases COCO | no aplica a robosuite | no | Apache-2.0 | GitHub |

No se dispone de datos comparativos con otros paquetes de percepción específicos para robosuite en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con renders sintéticos; no se ha probado con imágenes reales.
- Los modelos solo conocen los tamaños de objeto con los que se entrenaron (por ejemplo, el cubo de Lift de 40 mm o el mango del martillo de 20 cm); el benchmark fija los tamaños aleatorios de robosuite a esos valores y el estimador rechaza otros.
- Errores de pose elevados con oclusión del gripper (asa de puerta, decenas de mm), en la llave de trinquete (4-11°) y ambigüedades geométricas: caja de cereales invertida (aspecto frontal y trasero similares) y martillo con orientación a ~180°.
- Los archivos no están pensados para cargarse de forma aislada: requieren el código y la configuración de GDRNPP y las mallas de los objetos.
- La licencia Apache-2.0 cubre los pesos; GDRNPP y YOLOX son Apache-2.0 y las mallas provienen de robosuite (MIT), por lo que hay que respetar las atribuciones correspondientes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 17 de diciembre de 2026, sin historial de mantenimiento.
- No se documentan sesgos ni riesgos de alucinación en el sentido de modelos de lenguaje; el riesgo principal es el fallo de detección o de pose en condiciones de oclusión o ambigüedad.

## Enlaces

- Hugging Face: https://huggingface.co/tu-rbo/robosuite-gdrnpp-models
- Manifest de descarga: https://huggingface.co/tu-rbo/robosuite-gdrnpp-models/resolve/v2
- GDRNPP (código): https://github.com/shanice-l/gdrnpp_bop2022
- robosuite: https://robosuite.ai
