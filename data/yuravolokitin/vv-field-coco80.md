# yuravolokitin/vv-field-coco80

## Resumen

VV Field COCO-80 es un detector de objetos de la familia "volokitin-vision", publicado por el autor yuravolokitin como vista previa de investigación (v0.1.0). Detecta las 80 categorías estándar de COCO (personas, coches, bicicletas, etc.) y se distribuye en cuatro variantes (Base, Rank, Wide y Wide-Rank) que comparten un tronco ResNet-50 de TorchVision con inicialización ImageNet-1K V2, diferenciándose en el ancho y el rango de las capas de detección.

El modelo está orientado a detección de alta resolución y a la transferencia a dominios con objetos pequeños, aunque los propios autores advierten de que la transferencia a personas diminutas en imágenes aéreas es débil. Su relevancia práctica radica en que es un detector ligero (menos de 10 millones de parámetros) con inferencia offline autocontenida en un único ZIP con código Python ejecutable, lo que facilita su despliegue y su ajuste fino sobre datasets propios en formato COCO.

La variante recomendada por el autor, Wide-Rank, alcanza 33,80 AP de caja en COCO val2017 con 9.838.084 parámetros, a unas 44 FPS en una RTX 3090 con lote de tamaño uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa con tronco ResNet-50 (TorchVision, inicialización ImageNet-1K V2) y cabezas de detección con variantes de ancho y rango ("Wide", "Rank") |
| Parametros totales | 9.580.431 (Base y Rank); 9.838.084 (Wide y Wide-Rank) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Transporte con pesos de convolución a 12 bits por elemento que se restauran a FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de visión; las categorías COCO están en inglés) |
| Licencia | Código del proyecto bajo Apache-2.0; los pesos no tienen una declaración comercial en bloque y remiten a los términos de TorchVision, VisDrone y COCO |
| Formato de pesos | ZIP autocontenido con código de inferencia y receta; checkpoint PyTorch extraíble (`model.pt`) mediante el comando `unpack` |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa construido sobre un tronco ResNet-50 de TorchVision inicializado con pesos ImageNet-1K V2. Las cuatro variantes comparten tronco y se diferencian en el diseño de las cabezas: "Rank" y "Wide-Rank" introducen variantes de rango y ancho que mejoran ligeramente la precisión a costa de unas pocas FPS. El paquete de transporte almacena los pesos de convolución a 12 bits por elemento y los restaura a tensores FP32 en tiempo de carga.

El entrenamiento se realizó en tres fases: 32.000 actualizaciones sobre VisDrone2019-DET, 44.000 actualizaciones compartidas sobre COCO y 150.000 actualizaciones adicionales sobre COCO por variante. Los bundles publicados excluyen los datos de entrenamiento y el estado del optimizador. No se documenta el uso de RLHF, DPO ni técnicas de destilación; tampoco se especifica el número total de tokens o imágenes procesadas más allá de las actualizaciones indicadas.

## Capacidades

- Detección de objetos en las 80 categorías de COCO, incluyendo personas, coches y bicicletas.
- Inferencia offline autocontenida: el ZIP incluye código Python ejecutable, receta de inferencia e IDs de clase.
- Salida en JSON de cajas delimitadoras y generación de imágenes con superposición visual (`--overlay`).
- Ajuste fino sobre categorías propias usando datasets en formato COCO Detection.
- Extracción de checkpoint PyTorch (`model.pt`) para integración en pipelines existentes.
- Evaluación reproducible con pycocotools sobre COCO val2017.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente de visión.

## Casos de uso

- Detección de objetos en imágenes de alta resolución: el modelo está etiquetado como "high-resolution" y las variantes Wide/Wide-Rank están pensadas para escenas con objetos pequeños; se usaría para localizar personas y vehículos en fotografías de gran tamaño antes de un recorte o zoom posterior.
- Vigilancia y análisis de vídeo urbano: con 44 FPS en RTX 3090 a lote uno, es adecuado para procesar flujos de vídeo en tiempo real en tareas de conteo de peatones y vehículos, siempre que los objetos no sean demasiado pequeños.
- Ajuste fino sobre dominios propios: el comando `train` permite reentrenar sobre un dataset COCO Detection personalizado (por ejemplo, defectos industriales o productos en estantería) partiendo de los pesos preentrenados.
- Automatización de etiquetado y preanotación: las salidas JSON con cajas y puntuaciones pueden alimentar una herramienta de anotación para acelerar la creación de datasets propios.
- Integración en pipelines de visión por computador: la extracción de `model.pt` permite cargar el detector en un servicio PyTorch existente sin depender del ZIP de transporte.
- Análisis de imágenes aéreas o de dron con cautela: el modelo se entrenó inicialmente con VisDrone2019-DET, por lo que es aplicable a escenas de UAV, aunque el propio autor advierte de que la transferencia a personas diminutas en imágenes aéreas es débil (65 de 407 personas detectadas en 32 fotogramas de UAVid).
- Prototipado rápido en entornos sin conexión: al ser un ZIP autocontenido con código y pesos, se puede desplegar en máquinas aisladas verificando el SHA-256 antes de ejecutarlo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre COCO val2017 (5.000 imágenes, 100 detecciones por imagen, evaluados tras exportar y recargar el modelo):

| Modelo | Parametros | Box AP | AP50 | AP75 | Small AP | RTX 3090 FPS |
|---|---:|---:|---:|---:|---:|---:|
| Base | 9.580.431 | 30,88 | 48,82 | 33,37 | 18,09 | 48,30 |
| Rank | 9.580.431 | 31,30 | 49,46 | 33,91 | 17,74 | 44,21 |
| Wide | 9.838.084 | 33,49 | 51,32 | 36,41 | 18,49 | 43,18 |
| Wide-Rank | 9.838.084 | 33,80 | 51,80 | 36,82 | 18,11 | 44,04 |

Las FPS miden predicción sincronizada con lote de tamaño uno sobre imágenes COCO decodificadas, con umbral de puntuación 0,25, cuatro calentamientos y dos ejecuciones sobre 128 imágenes. El autor indica que estas velocidades aplican solo a la carga de trabajo COCO de su estación. Wide-Rank alcanzó 50,21 AP en la categoría "person" de COCO. No se publican comparativas con otros detectores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~9,8 millones de parámetros en FP32 el peso del modelo ocupa aproximadamente 39 MB, por lo que la VRAM vendrá dominada por las activaciones de la imagen de entrada.
- GPU recomendadas: el autor reporta mediciones en RTX 3090 (44,04 FPS para Wide-Rank con lote uno). No se documentan resultados en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; se recomienda una GPU con al menos 4-6 GB de VRAM para imágenes de resolución estándar, aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: ejecución directa del ZIP con Python 3.11-3.13, PyTorch ≥2.6, torchvision ≥0.21, Pillow ≥10.1 y NumPy ≥1.26; checkpoint `model.pt` extraíble para cargar en PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje).
- Latencia y throughput: 48,30 FPS (Base), 44,21 FPS (Rank), 43,18 FPS (Wide) y 44,04 FPS (Wide-Rank) en RTX 3090 con lote uno y umbral 0,25.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la información disponible. Los cuatro modelos de la propia familia se comparan entre sí en la tabla de benchmarks anterior. Como referencia de categoría, el modelo comparte tronco ResNet-50 con detectores clásicos de una etapa como los de TorchVision, pero no hay datos de rendimiento de esos modelos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Transferencia débil a personas diminutas en imágenes aéreas: en 32 fotogramas de UAVid detectó 65 de 407 personas etiquetadas (con 94 falsos positivos) y en cuatro imágenes 8K detectó 161 de 192 (con 36 falsos positivos); el autor indica que la muestra 8K es demasiado pequeña para generalizar.
- Es una vista previa de investigación (v0.1.0): no hay garantía de estabilidad de API ni de soporte a largo plazo.
- Licencia: Apache-2.0 cubre el código del proyecto, pero los pesos no tienen una declaración comercial en bloque; antes de desplegar hay que revisar el aviso de pesos de TorchVision, la licencia de VisDrone y los términos de uso de COCO.
- Sesgos: al entrenarse sobre COCO y VisDrone, hereda los sesgos de esas distribuciones (escenas urbanas, categorías occidentales, condiciones de iluminación típicas de esos datasets).
- Riesgo de alucinación: como todo detector, puede producir falsos positivos, especialmente en objetos pequeños o con oclusión; el autor reporta 94 y 36 falsos positivos en los conjuntos de prueba aéreos.
- Limitaciones de contexto o idioma: no aplica como modelo de lenguaje; las etiquetas de clase están en inglés y no hay soporte multilingüe.
- Los bundles excluyen datos de entrenamiento y estado del optimizador, por lo que no es posible reanudar el entrenamiento original exactamente.
- Las cifras de FPS son específicas de la estación de medición del autor y del flujo COCO; no deben extrapolarse sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/yuravolokitin/vv-field-coco80
- Descarga Wide-Rank: https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/VV-COCO-wide-rank.zip
- Checksums SHA-256: https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/SHA256SUMS
- Repositorio fuente: https://github.com/yvolokitin/volokitin-vision
- Protocolo de evaluación: https://github.com/yvolokitin/volokitin-vision/blob/vv-field-coco80-v0.1.0/benchmarks/cocolab.md
- Mirror en GitHub (release v0.1.0): https://github.com/yvolokitin/volokitin-vision/releases/tag/vv-field-coco80-v0.1.0
- Licencia Apache-2.0 del proyecto: https://github.com/yvolokitin/volokitin-vision/blob/vv-field-coco80-v0.1.0/LICENSE
- Documentación de ResNet-50 de TorchVision: https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.resnet50.html
- Aviso de pesos de TorchVision: https://docs.pytorch.org/vision/stable/models.html
- Dataset VisDrone2019-DET: https://github.com/VisDrone/VisDrone-Dataset
- Términos de uso de COCO: https://cocodataset.org/dataset/termsofuse.htm
