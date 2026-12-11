# Turhan123/gaugelens-dial-reader

## Resumen

gaugelens-dial-reader es un par de modelos ONNX especializados en la lectura automática de manómetros analógicos de aguja a partir de una fotografía. Lo desarrolla Turhan123 como componente por defecto de la biblioteca Python `gaugelens`, y resuelve un problema muy concreto de inspección industrial: digitalizar la lectura de indicadores analógicos sin hardware adicional, únicamente con una cámara y una CPU. Se compone de dos etapas: un detector D-FINE small afinado para localizar el dial y sus puntos clave, y un modelo de mapas de calor basado en ResNet-18 que localiza el pivote, la punta de la aguja y las marcas de mínimo y máximo.

La relevancia del modelo es doble. Por un lado, demuestra que una arquitectura ligera de detección y keypoints, entrenada con datos sintéticos y un conjunto pequeño de fotos reales, puede superar ampliamente a alternativas genéricas como Grounding DINO con SAM 2.1 o a un VLM de gran tamaño como Qwen3.5-9B en esta tarea específica. Por otro, su naturaleza experimental es explícita: el propio autor indica que solo el 52,6% de las lecturas quedan dentro del 2% de la escala completa, por debajo del umbral del 60% que su propio criterio de release exigía.

El modelo es pequeño (unos 102 MB en total entre los dos ficheros ONNX), se ejecuta en CPU con ONNX Runtime y se distribuye con licencia Apache 2.0, lo que facilita su integración en pipelines de inspección sin dependencias de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas: detector D-FINE small (fine-tuned) + modelo de mapas de calor ResNet-18 con tres capas de upsampling (estilo SimpleBaseline) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32) |
| Idiomas soportados | no disponible (no procesa texto; la escala se pasa como parámetros min/max/unit) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) |
| Tamano del repo | 0,1 GB |
| Ficheros | `dial_detector.onnx` (41 MB), `point_heatmaps.onnx` (61 MB) |
| Entrada detector | `pixel_values`: 1×3×640×640 float32, RGB en [0,1], foto completa estirada a cuadrado |
| Salida detector | `scores`: 1×300×5 tras sigmoide (clases dial, center, tip, min, max); `boxes`: 1×300×4 normalizadas (cx, cy, w, h) |
| Entrada heatmap | `image`: 1×3×256×256 float32, recorte del dial con normalización ImageNet |
| Salida heatmap | `heatmaps`: 1×4×64×64 (pivote, punta, marca mínima, marca máxima) |
| Modelo base | `ustc-community/dfine-small-coco` (commit `f79e65b5`) |
| Pipeline | keypoint-detection |

## Arquitectura y entrenamiento

El sistema se divide en dos redes que trabajan en cascada. La primera es un detector D-FINE small partido de los pesos COCO de `ustc-community/dfine-small-coco`, afinado para detectar el dial y tratar cada punto clave (centro, punta, mínimo, máximo) como una caja pequeña. La segunda es una ResNet-18 inicializada con pesos ImageNet de torchvision (`IMAGENET1K_V1`), a la que se añaden tres capas de upsampling al estilo SimpleBaseline para producir cuatro mapas de calor de 64×64. Cada punto se extrae como el pico de su mapa, refinado a resolución subpíxel.

El entrenamiento combinó 20.000 fotos sintéticas generadas por el propio proyecto (diales dibujados con etiquetas exactas, colocados sobre fotos CC0 de Poly Haven y sometidos a una cámara simulada) con 563 fotos reales, divididas por escena entre entrenamiento y validación y repetidas en cada pasada hasta constituir aproximadamente un cuarto de los datos vistos. Los recortes de entrenamiento del modelo de mapas de calor se desplazaron, escalaron y rotaron hasta 30° de forma aleatoria. Todo el cómputo se realizó en una única GPU Tesla T4 de Kaggle con PyTorch 2.11: 180 minutos para el detector (hasta agotar el límite de tiempo) y 153 minutos para el modelo de mapas de calor (hasta que la pérdida de validación dejó de mejorar). No se menciona RLHF ni DPO, al no ser un modelo generativo de lenguaje.

## Capacidades

- Lectura de manómetros analógicos de aguja a partir de una fotografía, con escala lineal asumida y vista frontal del dial.
- Detección del dial en la imagen completa y selección del de mayor puntuación (umbral 0,3; por debajo devuelve `no_gauge`).
- Localización subpíxel de cuatro puntos clave: pivote de la aguja, punta de la aguja, marca de mínimo y marca de máximo.
- Conversión geométrica de los puntos en un valor numérico dentro del rango `min`–`max` proporcionado por el usuario.
- Clasificación del estado de cada lectura: `ok`, `low_confidence`, `below_range`, `above_range`, `unreadable` o `no_gauge`.
- Tolerancia de hasta un 1% de la escala completa más allá de las marcas extremas, que se interpreta como el propio extremo.
- Ejecución en CPU con ONNX Runtime, sin necesidad de GPU.
- Inferencia offline con verificación de integridad SHA-256 de los ficheros.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.

## Casos de uso

- Inspección industrial en planta: un operario fotografía un manómetro con el móvil y la biblioteca devuelve el valor con su estado de confianza, permitiendo registrar lecturas en un sistema de mantenimiento sin sustituir el instrumento analógico.
- Monitorización remota con cámaras fijas: integrado en un pipeline que captura imágenes periódicas de diales en instalaciones, el modelo extrae la lectura y genera alertas cuando el estado es `above_range` o `below_range`.
- Digitalización de rondas de lectura: sustituir la transcripción manual de decenas de manómetros por un flujo automatizado que procesa lotes de fotos en CPU, con un coste de 0,39 s por imagen en un solo hilo de Apple M3.
- Verificación cruzada en auditorías: usar el modelo como segunda opinión sobre lecturas registradas manualmente, aprovechando la distinción entre `ok` y `low_confidence` para priorizar la revisión humana.
- Prototipado rápido de sistemas de visión industrial: al ser ONNX y Apache 2.0, sirve como componente listo para integrar en demos y pruebas de concepto de inspección sin entrenar un modelo propio.
- Investigación en lectura de instrumentos: el conjunto de evaluación congelado y el protocolo publicado en el repositorio permiten reproducir resultados y comparar nuevas propuestas contra esta línea base.
- Aplicaciones de campo sin conectividad: al ejecutarse en CPU y con pesos descargables y verificables, puede desplegarse en portátiles o dispositivos edge para leer diales en ubicaciones sin acceso a GPU ni a servicios en la nube.

## Benchmarks y rendimiento

Evaluación sobre el test set v1: 149 fotos de Wikimedia Commons de 138 manómetros, etiquetadas por el autor y congeladas junto al protocolo antes de evaluar ningún diseño. Resultados sobre las 137 fotos con valor legible; "FS" es escala completa de `min` a `max`.

| Medida | Resultado |
|---|---|
| Dentro del 2% FS | 52,6% [44,1; 60,9] |
| Confiadamente erróneo (`ok` pero más de 2% FS de desviación) | 9,5% [5,1; 14,7] |
| Erróneo marcado (`low_confidence` y más de 2% FS de desviación) | 21,2% |
| Abstención | 2,2% |
| Error mediano | 1,1% FS |
| Tiempo por foto | 0,39 s (un hilo de CPU de Apple M3) |

Comparativa en las mismas fotos, dentro del 2% FS:

| Diseño | Dentro del 2% FS |
|---|---|
| gaugelens-dial-reader (este modelo) | 52,6% |
| Línea base clásica de visión por computador | 0,7% |
| Grounding DINO con SAM 2.1, sin entrenamiento | 6,6% |
| VLM Qwen3.5-9B | 12,4% (confiadamente erróneo en el 84,7%) |

## Requisitos de hardware

- VRAM: no requiere GPU; ambos modelos suman unos 102 MB de pesos en float32 y se ejecutan en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; el diseño está pensado para CPU. Cualquier GPU compatible con ONNX Runtime podría acelerar la inferencia, pero no se documentan cifras.
- Cabe en cualquier equipo consumer: el consumo de memoria es mínimo y el tiempo medido es de 0,39 s por foto en un solo hilo de CPU de Apple M3.
- Opciones de despliegue: ONNX Runtime (vía la biblioteca `gaugelens` o directamente sobre los ficheros ONNX); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 0,39 s por imagen en un hilo de CPU de Apple M3; no se publican cifras de throughput en lote ni en otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Dentro del 2% FS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gaugelens-dial-reader | Detección + keypoints (ONNX) | Fine-tuning con datos sintéticos y reales | 52,6% | Apache 2.0 | Hugging Face + biblioteca `gaugelens` |
| Grounding DINO + SAM 2.1 | Detección abierta + segmentación | Sin entrenamiento específico | 6,6% | no disponible en la información | Pública |
| Qwen3.5-9B | VLM generativo | Preentrenamiento general | 12,4% | no disponible en la información | Pública |
| Línea base clásica de visión por computador | Procesamiento de imagen clásico | Sin entrenamiento | 0,7% | no disponible en la información | Implementación del propio proyecto |

## Limitaciones y advertencias

- Modelo marcado como experimental por el propio autor: el 52,6% de lecturas dentro del 2% FS queda por debajo del 60% exigido por su criterio de release; hay que verificar las lecturas antes de confiar en ellas.
- La aguja en reposo sobre su tope, en el mínimo o justo por debajo, es la principal debilidad: en 69 de las 137 fotos de test la aguja está en esa posición (la información disponible se corta en este punto).
- Un 9,5% de lecturas son confiadamente erróneas (estado `ok` con más de 2% FS de desviación), lo que limita su uso desatendido en producción.
- Asume escala lineal y vista frontal del dial; diales no lineales, con perspectiva pronunciada u oclusión pueden degradar la lectura.
- Requiere que el usuario proporcione `min`, `max` y `unit` tal como aparecen impresos en el dial; no los infiere de la imagen.
- El detector descarta la imagen si ningún dial supera una puntuación de 0,3, lo que puede producir falsos `no_gauge` en fotos difíciles.
- Entrenado con 20.000 imágenes sintéticas y solo 563 fotos reales, lo que puede limitar la generalización a dominios visuales distintos.
- No procesa texto ni mantiene conversación; no es adecuado para tareas de lenguaje, agentes o razonamiento.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Turhan123/gaugelens-dial-reader
- Repositorio de la biblioteca gaugelens: https://github.com/turhanGoksu/gaugelens
- Código del lector (reader.py): https://github.com/turhanGoksu/gaugelens/blob/main/src/gaugelens/reader.py
- Evaluación y protocolo (test_set_v1): https://github.com/turhanGoksu/gaugelens/tree/main/evaluation/test_set_v1
- Modelo base D-FINE small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- Paper de SimpleBaseline (Xiao et al., 2018): no disponible en la información proporcionada
