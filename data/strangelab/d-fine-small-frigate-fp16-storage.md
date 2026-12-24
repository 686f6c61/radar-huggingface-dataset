# strangelab/d-fine-small-frigate-fp16-storage

## Resumen

`strangelab/d-fine-small-frigate-fp16-storage` es una conversión de almacenamiento del grafo ONNX `dfine_s_obj2coco.onnx` del proyecto D-FINE, publicada por Strange Lab bajo licencia Apache-2.0. El objetivo es sustituir el modelo D-FINE Small de detección de objetos de COCO que se usa en Frigate (sistema open source de vigilancia NVR) por una versión más compacta: 21,30 MB frente a los 41,75 MB del grafo original, sin cambiar la arquitectura de la red ni el postprocesado estándar de Frigate.

La conversión almacena los pesos finitos grandes en float16 y los convierte a float32 antes de llegar a sus operadores originales, añadiendo operadores de cast al grafo. El modelo mantiene la entrada estándar de D-FINE de 640 × 640 píxeles en formato NCHW, RGB y float, y se ejecuta con el detector ONNX de Frigate sobre CPU.

Es relevante porque reduce casi a la mitad el tamaño de descarga del detector con una alteración mínima del comportamiento: en 20 imágenes de validación de COCO devolvió exactamente las mismas 134 detecciones y las mismas clases que el grafo original, con IoU mínimo de 0,98 entre cajas correspondientes y una diferencia máxima de score de 0,00182. El modelo base pertenece a la familia D-FINE Small, un detector de objetos transformer de la familia RT-DETR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE Small (detector de objetos de la familia transformer RT-DETR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen de 640 × 640) |
| Tipos de cuantizacion | Pesos grandes en float16 con cast a float32 antes de los operadores originales (fp16-storage) |
| Idiomas soportados | no disponible (las etiquetas de clase son las 80 de COCO) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (NCHW, float, entrada RGB de 640 × 640) |

## Arquitectura y entrenamiento

El modelo es una conversión de almacenamiento del grafo `dfine_s_obj2coco.onnx` publicado en `bukuroo/D-FINE-ONNX` (revisión `d102939`), que a su vez deriva de D-FINE de Peterande y colaboradores. D-FINE es una arquitectura de detección de objetos de tipo transformer (familia RT-DETR) con decodificador de regresión refinada; la variante "Small" se ha entrenado sobre COCO y expone 80 clases.

El proceso de conversión no reentrena ni modifica la arquitectura de la red: se limita a aplicar cambios en el almacenamiento de los pesos, guardando los pesos finitos grandes en float16 y añadiendo operadores de cast a float32 antes de los operadores originales. El resultado es un grafo ONNX que conserva las entradas estándar de D-FINE (640 × 640, NCHW, RGB, float) y funciona con el postprocesado de serie de Frigate sin reentrenamiento ni ajuste adicional. No se documentan datos de entrenamiento propios para esta conversión, ni composición de dataset, ni refinamiento con RLHF o DPO, dado que no se trata de un entrenamiento nuevo.

## Capacidades

- Detección de objetos en imágenes e fotogramas de vídeo con las 80 clases de COCO, usando la etiqueta `coco-80.txt` como labelmap.
- Entradas de imagen estándar de 640 × 640 píxeles, formato NCHW, RGB y tipo float, compatibles con la configuración `model_type: dfine` de Frigate.
- Inferencia con el detector `onnx` de Frigate en CPU (el equipo de origen la ha ejecutado en el contenedor oficial de Frigate 0.18.3 para Linux).
- Almacenamiento compacto de pesos en float16 con cast a float32 antes de cada operador, que reduce el tamaño del grafo de 41,75 MB a 21,30 MB manteniendo el comportamiento de detección.
- No dispone de capacidades de generación de texto, razonamiento, código, visión conversacional, tool calling ni agentes; el modelo es exclusivamente un detector de objetos.

## Casos de uso

- Detección de personas, vehículos y objetos en cámaras de vigilancia dentro de Frigate: el grafo se instala en `/config/model_cache` y se configura como `model_type: dfine` en el detector ONNX, sustituyendo al grafo original de 41,75 MB por uno de 21,30 MB con el mismo postprocesado.
- Despliegues con almacenamiento o ancho de banda limitado: al reducir a la mitad el tamaño de descarga, la imagen de contenedor y el caché de modelos de Frigate crecen menos y las actualizaciones son más rápidas.
- Vigilancia doméstica en equipos sin GPU: la inferencia se ejecuta en CPU a través del detector ONNX de Frigate, sin necesidad de recursos de aceleración dedicados.
- Reescaneo y clasificación de archivos de vídeo almacenados: el modelo puede aplicarse fotograma a fotograma para etiquetar eventos con las clases de COCO y filtrar detecciones por la puntuación de confianza de stock de Frigate (corte en 0,40).
- Integración en pipelines de videovigilancia que ya usan D-FINE Small: la conversión no cambia la entrada (640 × 640, NCHW, RGB) ni el postprocesado, por lo que se puede sustituir el modelo sin rehacer la tubería de detección.
- Evaluación y benchmarking locales de detectores ONNX: al ser una conversión verificada contra el grafo original, sirve como referencia para comparar el impacto de almacenar pesos en float16 frente a float32 en las métricas de detección.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` de la model card del autor, que indica expresamente que las métricas se verificaron solo de forma parcial (`verified: false`) y que miden recuentos de detecciones, no precisión ni recall.

| Metrica | Valor |
|---|---|
| Tamano del grafo ONNX (MB) | 21,3 |
| Tamano del grafo ONNX de referencia (MB) | 41,75 |
| Detecciones en 20 imagenes de validacion de COCO (recuento) | 134 |
| Detecciones en 20 fotogramas de una camara fija (recuento) | 223 |
| Detecciones con el modelo de stock en los mismos fotogramas (recuento) | 222 |

La model card aporta además el detalle de la verificación: en las 20 imágenes de validación de COCO, ambos grafos devolvieron 134 detecciones, con las mismas clases en todas las imágenes, IoU mínimo de 0,98 entre cajas correspondientes y una diferencia máxima de score de 0,00182. En el vídeo de una cámara fija, 18 de 20 fotogramas cumplieron las tolerancias de acuerdo de detección: un fotograma tuvo una detección extra con score 0,4011, justo por encima del umbral de 0,40, y en otro una caja pequeña no alcanzó el IoU de 0,98 y su score cambió en 0,0149. No se publican resultados de benchmarks de precisión o recall (MMLU, HumanEval, GSM8K, etc.), que no aplican a este modelo.

## Requisitos de hardware

- VRAM o memoria para inferencia: no disponible. La model card solo indica ejecuciones en CPU mediante el detector ONNX de Frigate; no se miden memoria pico ni consumo.
- GPU recomendadas: no disponibles. Las pruebas documentadas son en CPU, dentro del contenedor de Frigate 0.18.3 para Linux; no se indica compatibilidad con GPU ni aceleradores.
- Compatibilidad con GPU de consumo: no verificada ni documentada en la información disponible.
- Opciones de despliegue: detector `onnx` de Frigate (línea de configuración indicada en la model card), cargando `dfine-s-frigate-fp16-storage.onnx` en la carpeta montada como `/config/model_cache`. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, que no son formatos aplicables a este grafo.
- Latencia y throughput: no disponibles. La model card indica expresamente que el seguimiento completo de cámara, la precisión etiquetada, la memoria pico y el throughput quedan sin medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (medida) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/d-fine-small-frigate-fp16-storage | no disponible | 640 × 640, NCHW | 21,30 MB de grafo; 134 detecciones en COCO val (20 imgs) | Apache-2.0 | Hugging Face, ONNX |
| bukuroo/D-FINE-ONNX (`dfine_s_obj2coco.onnx`) | no disponible | 640 × 640, NCHW | 41,75 MB de grafo; 134 detecciones en COCO val (20 imgs) | Apache-2.0 | Hugging Face, ONNX |
| D-FINE (Peterande y colaboradores) | no disponible (variante Small) | 640 × 640 | no disponible en la información proporcionada | Apache-2.0 | GitHub, repositorio del proyecto |

## Limitaciones y advertencias

- Las medidas publicadas son recuentos de detecciones sobre 20 imágenes y 20 fotogramas, no precision, recall ni mAP etiquetados; no sirven para certificar la calidad de detección.
- En el vídeo de cámara fija, 2 de 20 fotogramas no cumplieron las tolerancias de acuerdo: una detección extra con score 0,4011 justo sobre el umbral de 0,40 y una caja pequeña con IoU por debajo de 0,98 y score con una variación de 0,0149. Para obtener exactamente el comportamiento de stock debe usarse el grafo float32 original.
- No se han medido el seguimiento completo de cámara, la precisión etiquetada, la memoria pico ni el throughput; las pruebas se limitan al detector ONNX en CPU.
- El modelo hereda los sesgos y limitaciones de D-FINE Small entrenado sobre COCO: 80 clases, dominio de fotografía general y riesgo de falsos positivos o negativos fuera de distribución (cámaras nocturnas, ángulos extremos, oclusiones).
- La licencia Apache-2.0 permite uso comercial y modificaciones con atribución; al ser un derivado, conviene mantener los avisos de licencia y la atribución a D-FINE y a bukuroo/D-FINE-ONNX.
- El repositorio figura con 0,0 GB de tamaño, 0 descargas y 0 likes, y no se documentan idiomas ni etiquetas de uso más allá del detectado de objetos, por lo que la validación comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/d-fine-small-frigate-fp16-storage
- Model card y mediciones de Strange Lab: https://huggingface.co/strangelab/d-fine-small-frigate-fp16-storage/blob/9456a2dbac3840a68eb25267fe683a81d4e6ae27/README.md
- Modelo base bukuroo/D-FINE-ONNX: https://huggingface.co/bukuroo/D-FINE-ONNX/tree/d102939df7f0d72e2796e25c40a530f79a4e4fcc
- Repositorio D-FINE (Peterande y colaboradores): https://github.com/Peterande/D-FINE
- Clip de referencia OpenCV (vtest.avi): https://github.com/opencv/opencv/blob/5728f796f6860246134066b4338c31c612adde77/samples/data/vtest.avi
