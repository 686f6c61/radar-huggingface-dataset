# tuannw/dfine-tasks

## Resumen

dfine-tasks es una colección de cabezales (heads) que añaden segmentación de instancias y cajas orientadas a los detectores D-FINE originales sin modificar el detector subyacente. Lo desarrolla el usuario tuannw y se publica bajo licencia Apache-2.0 en Hugging Face. El problema que resuelve es práctico: permite obtener máscaras y cajas rotadas a partir de un detector COCO ya entrenado, manteniendo intactos los pesos del detector y reutilizando una única pasada del backbone para todas las tareas.

La propuesta es relevante porque evita reentrenar el detector completo para añadir segmentación. El repositorio incluye quince ficheros safetensors autocontenidos, uno por combinación de tamaño (n, s, m, l, x) y tarea (detección, segmentación, cajas orientadas). Los tamaños van de 3,80M parámetros en el detector nano hasta 62,85M en el xlarge, con cabezales de entre 0,41M y 1,67M parámetros adicionales.

La arquitectura del detector es D-FINE, un transformer de detección, y las cajas orientadas no tienen pesos propios: se calculan como el rectángulo de área mínima de cada máscara. El modelo está pensado para visión por computador en producción, no para generación de texto, y no dispone de ventana de contexto lingüístico ni de capacidades multilingües.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer) + MaskHead (pixel decoder + MLP de 3 capas) |
| Parametros totales | 4,21M (n) / 11,93M (s) / 21,22M (m) / 32,94M (l) / 64,53M (x) para la variante seg |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 para det y FP16 en el ejemplo de uso) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El detector es D-FINE en su versión COCO publicada por ustc-community, sin cambios bit a bit. Sobre él se añade un MaskHead: un pixel decoder que opera sobre los mapas del encoder de D-FINE (strides 8, 16 y 32; en el tamaño n se añade además la etapa stride 8 del backbone) y produce una representación E a stride 4. Un MLP de 3 capas convierte cada una de las 300 queries del decoder en un vector, y la máscara se obtiene como el producto escalar entre ese vector y E, dando una máscara por query de resolución 160x160.

El diseño y los pesos iniciales del cabezal provienen de D-FINE-seg (Apache-2.0, linaje solo COCO). El cabezal se entrenó durante una época sobre COCO train2017 con el detector original congelado. Las cajas orientadas no requieren entrenamiento: se calculan como el rectángulo de área mínima de cada máscara mediante búsqueda de ángulo en GPU. Los tamaños de cabezal son 0,41M (n) y 1,58M (s, m, l), salvo x con 1,67M.

## Capacidades

- Detección de objetos en 80 clases COCO con cajas, puntuaciones y logits de clase.
- Segmentación de instancias: una máscara por query (300 máscaras por imagen a resolución 160x160).
- Cajas orientadas (OBB) derivadas de las máscaras, sin pesos adicionales.
- Segmentación semántica derivada de las máscaras (80 cosas más fondo).
- Reutilización de una única pasada del backbone para las tres tareas.
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Capacidades especiales: ninguna de tipo thinking mode, visión generativa, audio o texto.

## Casos de uso

- Detección de objetos en imágenes aéreas o satelitales: las cajas orientadas permiten ajustar objetos rotados (barcos, vehículos, edificios) allí donde las cajas alineadas a los ejes pierden precisión, usando la variante obb sin entrenamiento adicional.
- Inspección industrial: la segmentación de instancias a 160x160 permite localizar y separar piezas o defectos en cadenas de producción, reutilizando el detector COCO congelado y añadiendo solo el cabezal.
- Análisis de documentos y escenas: la segmentación semántica derivada de las máscaras sirve para separar regiones de interés en imágenes de escena, con la ventaja de que el detector no se ha modificado y se puede sustituir por otra versión COCO.
- Prototipado rápido en visión: al mantener el detector bit a bit, un equipo puede evaluar detección y segmentación con el mismo checkpoint y comparar resultados sin reentrenar, lo que acelera la validación de pipelines.
- Sistemas de conteo y seguimiento: la detección con 300 queries y las máscaras por query permiten contar instancias y asociarlas entre fotogramas en vídeo, con el coste de una sola pasada del backbone.
- Investigación en destilación o adaptación de cabezales: el diseño desacoplado (detector congelado + cabezal entrenable) sirve como base para experimentar con nuevas cabezas de segmentación u orientación sobre D-FINE sin tocar el detector.
- Despliegue en entornos con recursos limitados: la variante nano (4,21M parámetros en seg) es adecuada para dispositivos con poca VRAM, manteniendo detección y segmentación en un único modelo.

## Benchmarks y rendimiento

Resultados sobre COCO val2017, primeras 500 imágenes (det mAP sobre 5000 imágenes). Semantic = 80 cosas más fondo a partir de las máscaras. OBB = IoU rotado frente a `cv2.minAreaRect` de la máscara ground-truth.

| Size | det mAP (5000 imgs) | mask AP | AP75 | sem mIoU | pixel acc | OBB IoU | OBB IoU ≥ 0,75 |
|---|---|---|---|---|---|---|---|
| n | 42,8 | 34,8 | 35,7 | 53,3 | 87,8 | 75,9 | 55,7% |
| s | 48,4 | 39,9 | 41,0 | 55,4 | 88,2 | 76,6 | 58,4% |
| m | 52,2 | 42,1 | 43,9 | 60,7 | 89,4 | 77,0 | 58,7% |
| l | 53,9 | 42,9 | 44,2 | 61,5 | 89,7 | 77,1 | 59,7% |
| x | 55,7 | 44,4 | 46,9 | 64,1 | 90,6 | 77,6 | 60,6% |

Comparación con D-FINE-seg, que ajusta el detector completo para máscaras, sobre las mismas imágenes: 37,4 / 41,7 / 44,1 / 45,5 / 46,6 mask AP. Los cabezales de dfine-tasks conservan el 93–96% de ese rendimiento con el detector intacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con parámetros de 4,21M a 64,53M y entrada 640x640, las variantes nano y small caben holgadamente en GPU de consumo.
- GPU recomendadas: no disponible; el ejemplo de uso emplea CUDA y tensores en FP16.
- ¿Cabe en GPU de consumo? Las variantes n, s y probablemente m sí, dado su reducido número de parámetros; l y x requieren comprobar memoria en la práctica.
- Opciones de despliegue: PyTorch nativo mediante el repositorio github.com/tuan2k33/dfine-tasks; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros (seg) | Contexto | Mask AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dfine-tasks (l) | 32,94M | no aplica | 42,9 | Apache-2.0 | Hugging Face |
| D-FINE-seg (l) | no disponible | no aplica | 45,5 | Apache-2.0 | GitHub / pesos COCO |
| D-FINE original (l) | 31,36M (det) | no aplica | no aplica (solo detección) | Apache-2.0 | Hugging Face / GitHub |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de otras alternativas de segmentación u OBB para contrastar.

## Limitaciones y advertencias

- El detector está congelado: la calidad de las máscaras depende de las queries y mapas del D-FINE COCO original; no se ha ajustado el detector para segmentación.
- El cabezal se entrenó solo una época sobre COCO train2017, lo que puede limitar la precisión en clases o dominios poco representados.
- Las cajas orientadas se derivan de las máscaras y heredan sus errores; el OBB IoU ronda 76–78 y solo el 55–61% de los objetos alcanza IoU ≥ 0,75.
- El modelo está entrenado exclusivamente en COCO (80 clases); no cubre clases fuera de ese conjunto sin reentrenamiento.
- Riesgo de falsos positivos y de máscaras imprecisas en objetos pequeños u ocluidos, propio de un detector COCO.
- No hay capacidades de texto, multilingües ni de agente; no debe presentarse como modelo de lenguaje.
- Licencia Apache-2.0 permite uso comercial, pero las imágenes de COCO están sujetas a los términos de Flickr y las anotaciones a CC BY 4.0; conviene revisar el NOTICE del repositorio.
- No se documentan sesgos específicos ni evaluaciones fuera de COCO val2017.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuannw/dfine-tasks
- Repositorio de código, entrenamiento y evaluación: https://github.com/tuan2k33/dfine-tasks
- D-FINE original: https://github.com/Peterande/D-FINE
- D-FINE-seg: https://github.com/ArgoHA/D-FINE-seg
- Detector base nano: https://huggingface.co/ustc-community/dfine-nano-coco
- Detector base small: https://huggingface.co/ustc-community/dfine-small-coco
- Detector base medium: https://huggingface.co/ustc-community/dfine-medium-coco
- Detector base large: https://huggingface.co/ustc-community/dfine-large-coco
- Detector base xlarge: https://huggingface.co/ustc-community/dfine-xlarge-coco
