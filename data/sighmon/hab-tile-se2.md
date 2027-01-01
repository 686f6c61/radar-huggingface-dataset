# sighmon/hab-tile-se2

## Resumen
`hab-tile-se2` es un par de clasificadores de imagen ONNX que etiquetan un tile de Sentinel-2 L2A de 256×256 píxeles (10 m por píxel, unos 2,56 km de ancho) como probable floración algal nociva (HAB) o no. Lo publica Simon Loffler (@sighmon) como modelos de demostración e investigación para computación de borde en satélite, concretamente dimensionados para el Spiral Blue SE-2 (NVIDIA Jetson Orin NX 16 GB, JetPack 6.2, TensorRT 10.3, 10-25 W). El autor declara explícitamente que no está afiliado ni respaldado por Spiral Blue, y que ninguno de los dos modelos se ha ejecutado en hardware Jetson ni con TensorRT.

Se ofrecen dos variantes: una CNN pequeña con convoluciones separables en profundidad entrenada desde cero (212.257 parámetros, 849.076 bytes en ONNX, recomendada para el SE-2) y una ResNet-18 inicializada con pesos Sentinel-2 de BigEarthNet v2 (11.198.977 parámetros, 44.788.166 bytes en ONNX, la más precisa según AUROC de validación). Ambos modelos reciben reflectancia Sentinel-2 L2A en números digitales sin dividir y devuelven una probabilidad ya pasada por sigmoide, con normalización y downsample 2×2 incorporados en el propio grafo ONNX.

La relevancia actual es doble: por un lado, la detección de HAB en aguas abiertas es un problema operativo de observación de la Tierra donde la inferencia a bordo reduce la latencia de alerta y el volumen de datos descargados; por otro, el proyecto documenta de forma inusualmente rigurosa la fuga de datos por división aleatoria y la convención de offset de reflectancia de la línea base 04.00 de Sentinel-2 L2A, dos escollos habituales al reutilizar datasets de teledetección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: CNN pequeña con convoluciones separables en profundidad (desde cero) y ResNet-18 inicializada desde BigEarthNet v2 (Sentinel-2) |
| Parametros totales | 212.257 (CNN pequeña) / 11.198.977 (ResNet-18) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imagen, entrada 256×256) |
| Tipos de cuantizacion | No disponible (el autor indica que TensorRT no se ha ejecutado) |
| Idiomas soportados | No disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (`models/hab_tile_small_cnn.onnx`, `models/hab_tile_resnet18_ben.onnx`) |

Detalles adicionales de entrada y salida:

| Parametro | Valor |
|---|---|
| Entrada | `reflectance_dn` float32, 1×11×256×256 (CNN pequeña) o 1×10×256×256 (ResNet-18) |
| Bandas | 11: B01-B08, B8A, B11, B12 (CNN pequeña); 10: B02-B08, B8A, B11, B12 (ResNet-18) |
| Salida | `hab_probability` float32, un valor por tile con sigmoide aplicada |
| Umbral | 0,5873 (CNN pequeña) / 0,5848 (ResNet-18) |
| Libreria | onnxruntime |
| Tarea | image-classification (clasificación binaria por tile) |

## Arquitectura y entrenamiento
La variante pequeña es una CNN con convoluciones separables en profundidad entrenada desde cero, pensada para minimizar el coste de cómputo y memoria en un ordenador de borde espacial. La variante grande es una ResNet-18 inicializada con los pesos Sentinel-2 de `BIFOLD-BigEarthNetv2-0/resnet18-s2-v0.2.0` y ajustada sobre el dataset de HAB. En ambos casos el grafo ONNX incluye el preprocesado: división por 10000, estandarización por banda y un downsample por average pooling 2×2. El umbral de decisión se eligió maximizando la accuracy balanceada en el split de validación agrupado por localización.

Los datos de entrenamiento provienen de AMFITRITE open-waters HAB Sentinel-2 (CC BY 4.0), curado por Konstantinos Pikounis en el marco de los proyectos AMFITRITE y dAIEDGE: 2.982 tiles, de los cuales 1.445 son HAB, 1.317 no HAB, 110 de nubes y 110 de tierra. Las etiquetas combinan recuentos celulares in situ con comprobaciones asistidas por modelo. No hay tiles de Australia. La partición se hizo agrupando en 222 grupos de localización todos los tiles a menos de 10 km entre sí, y asignando grupos completos a entrenamiento (150), validación (36) y test (36), sin compartir ningún grupo; el test contiene 483 tiles. Esta agrupación es importante porque los tiles no HAB imputados reutilizan localizaciones de tiles HAB en otras fechas, de modo que un split aleatorio filtraría localizaciones.

## Capacidades
- Clasificación binaria por tile de Sentinel-2 L2A orientada a la detección de floraciones algales nocivas.
- Distinción entre aguas con firma de HAB, agua clara, nube y tierra, con tasas de falsos positivos reportadas por categoría.
- Entrada de 11 bandas multiespectrales (B01-B08, B8A, B11, B12) en la CNN pequeña y 10 bandas (B02-B08, B8A, B11, B12) en la ResNet-18.
- Preprocesado integrado en el modelo ONNX: escalado por 10000, estandarización por banda y downsample 2×2, lo que simplifica la integración en pipelines de borde.
- Inferencia en ONNX Runtime con CPU monohilo y tiempos en el orden de milisegundos por tile.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es exclusivamente un clasificador de imágenes.

## Casos de uso
- Detección temprana a bordo de satélites de observación de la Tierra: la CNN pequeña (212.257 parámetros, 849.076 bytes en ONNX) cabe en el presupuesto de 10-25 W de un Jetson Orin NX 16 GB, lo que permite marcar tiles candidatos a HAB antes de decidir qué descargar a tierra y reducir el volumen de enlace descendente.
- Filtrado previo en pipelines de ingestión en la nube: el modelo consume tiles Sentinel-2 L2A de 256×256 con 10 m de resolución y devuelve una probabilidad por tile, de modo que se puede aplicar como primera etapa antes de modelos más caros o de la revisión humana.
- Monitorización operativa de calidad de agua en aguas abiertas costeras: con la ResNet-18 (mejor AUROC de validación, 0,924) sobre tiles de 2,56 km se pueden generar alertas por localización y fecha, recordando que debe mantenerse la convención de offset de reflectancia del producto de origen.
- Validación y auditoría de datasets de teledetección: los scripts de `infer.py` reproducen las puntuaciones de la evaluación PyTorch con una tolerancia de 2e-6, lo que permite usar los modelos como referencia para comprobar preprocesados y convenciones de reflectancia.
- Investigación sobre fuga de datos y diseño de particiones: el proyecto acompaña un experimento que compara split aleatorio y split agrupado por localización sobre los mismos 483 tiles de test (accuracy 0,9275 frente a 0,8737), útil como caso de estudio metodológico.
- Sistemas de alerta con presupuesto de cómputo muy ajustado: la CNN pequeña consigue una accuracy de test de 0,863 con 1,30 ms de mediana en CPU monohilo, lo que la hace adecuada para plataformas de borde con CPU limitada y sin GPU dedicada.
- Prototipado de cadenas de cuantización y despliegue en TensorRT: aunque el autor advierte de que TensorRT no se ha probado, disponer de grafos ONNX con salida sigmoide y preprocesado embebido simplifica el paso a formatos de motor de inferencia en hardware Jetson.

## Benchmarks y rendimiento
Evaluación sobre el split de test separado por localización (483 tiles) con umbrales fijados en validación. Los intervalos del 95 % son bootstrap sobre grupos de localización.

| Modelo | AUROC val | Accuracy test (IC 95 %) | AUROC test | Recall HAB | FPR agua clara | FPR nube | FPR tierra |
|---|---|---|---|---|---|---|---|
| ResNet-18 BigEarthNet, sin máscara (elegido en validación) | 0,924 | 0,874 (0,818-0,903) | 0,938 | 0,786 | 0,064 | 0,000 | 0,000 |
| CNN pequeña, sin máscara (recomendada para el SE-2) | 0,915 | 0,863 (0,818-0,896) | 0,924 | 0,821 | 0,113 | 0,107 | 0,000 |
| CNN pequeña, con máscara de agua | 0,900 | 0,859 (0,817-0,890) | 0,926 | 0,821 | 0,138 | 0,000 | 0,000 |
| ResNet-18 BigEarthNet, con máscara de agua | 0,915 | 0,834 (0,801-0,875) | 0,912 | 0,857 | 0,236 | 0,000 | 0,000 |
| ResNet-18 AMFITRITE publicado (no separado por localización) | no disponible | 0,971 | 0,993 | 0,955 | 0,020 | 0,000 | 0,000 |

Sobre tiles de test de agua abierta únicamente (427 tiles: 224 HAB y 203 no HAB), la ResNet-18 obtiene accuracy 0,857 y la CNN pequeña 0,852. El experimento de fuga con split aleatorio de la misma ResNet-18 alcanza accuracy 0,9275 frente a 0,8737 del modelo agrupado, habiendo entrenado con 349 de los 483 tiles de test. El ResNet-18 Universal de AMFITRITE publicado se entrenó con un split no agrupado por localización, por lo que probablemente vio la mayoría de los tiles de test y su puntuación no constituye una comparación limpia.

Tiempos de inferencia (mediana de 100 ejecuciones, ONNX Runtime en CPU, 1 hilo, sobre una máquina virtual con 8 vCPU Intel Xeon compartida; no es un Jetson):

| Modelo | Tiempo mediano |
|---|---|
| CNN pequeña | 1,30 ms |
| ResNet-18 | 8,70 ms |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible para GPU. En CPU, el modelo ONNX de la CNN pequeña ocupa 849.076 bytes y el de la ResNet-18 44.788.166 bytes, cifras que dan una cota inferior del espacio de pesos.
- GPU objetivo: NVIDIA Jetson Orin NX 16 GB en el ordenador Spiral Blue SE-2 (JetPack 6.2, TensorRT 10.3, 10-25 W), aunque el autor advierte de que no se ha ejecutado en hardware Jetson ni con TensorRT.
- Cabe en GPU de consumo: no disponible como dato medido; por tamaño de parámetros, ambos modelos son muy pequeños, pero no se han publicado cifras de VRAM.
- Opciones de despliegue: ONNX Runtime (librería declarada), `infer.py` con numpy y onnxruntime, y una ruta prevista hacia TensorRT no verificada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput: 1,30 ms de mediana para la CNN pequeña y 8,70 ms para la ResNet-18, en CPU monohilo sobre Xeon compartido. No hay mediciones en Jetson ni en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sighmon/hab-tile-se2` CNN pequeña | 212.257 | Tile 256×256, 11 bandas | AUROC test 0,924; accuracy 0,863 | cc-by-4.0 | ONNX en Hugging Face |
| `sighmon/hab-tile-se2` ResNet-18 | 11.198.977 | Tile 256×256, 10 bandas | AUROC test 0,938; accuracy 0,874 | cc-by-4.0 | ONNX en Hugging Face |
| AMFITRITE Sentinel2 HAB Universal ResNet-18 | no disponible | Tile Sentinel-2 | Accuracy 0,971 y AUROC 0,993, pero con split no agrupado por localización y probable solapamiento con el test | no disponible | Hugging Face (`kostaspic/AMFITRITE-Sentinel2-HAB-Universal-ResNet18`) |
| ResNet-18 BigEarthNet v2 Sentinel-2 (`BIFOLD-BigEarthNetv2-0/resnet18-s2-v0.2.0`) | no disponible | Sentinel-2 | Modelo base de clasificación de cobertura terrestre, no específico de HAB | no disponible | Hugging Face |

## Limitaciones y advertencias
- Modelos de demostración e investigación: el autor indica que no están afiliados, respaldados ni probados por Spiral Blue, que no se han ejecutado en hardware Jetson y que TensorRT no se ha probado.
- Convención de offset de reflectancia: la línea base 04.00 de Sentinel-2 L2A (25 de enero de 2022) introdujo `BOA_ADD_OFFSET = -1000`. Los tiles de AMFITRITE mezclan ambas convenciones y los modelos aprendieron de esa mezcla; sobre tiles de test de agua abierta de la era con offset rinden mejor manteniéndolo (ResNet-18 0,870 frente a 0,766 sin offset; CNN pequeña 0,896 frente a 0,779). Si el producto ya trae el offset eliminado (por ejemplo, Element84 Earth Search para línea base 04.00 o posterior), hay que sumar 1000 a cada banda no nula antes de inferir (`infer.py --add-offset`); no debe hacerse en productos anteriores a 2022.
- Fuga por split aleatorio: entrenar con partición aleatoria de tiles infla la accuracy en varios puntos (0,9275 frente a 0,8737 en el mismo test) porque 349 de los 483 tiles de test quedan vistos en entrenamiento. Cualquier comparación con modelos publicados sin agrupación por localización debe leerse con cautela.
- Tasas de falsos positivos notables en agua clara: 0,064 sin máscara para la ResNet-18 y 0,113 para la CNN pequeña, que sube a 0,138 con máscara de agua. La CNN pequeña sin máscara marca además un 10,7 % de falsos positivos en tiles de nube.
- Cobertura geográfica limitada: el dataset no contiene tiles de Australia y la validación adicional del autor se hace sobre siete escenas de 2026 de Adelaida, golfo de San Vicente, suroeste de la península de Yorke y Point Turton; el comportamiento fuera de esas regiones no está documentado.
- Recuerdo de HAB moderado: 0,786 en la ResNet-18 y 0,821 en la CNN pequeña, insuficiente para usar el modelo como único criterio de alerta sanitaria o ambiental.
- Repositorio con tamaño declarado de 0,0 GB y sin descargas registradas en el momento de la consulta; conviene verificar la disponibilidad de los ficheros ONNX antes de integrarlos.
- Licencia CC BY 4.0: permite uso comercial con atribución (autor y enlace a la licencia, e indicación de cambios), pero el modelo deriva de pesos de BigEarthNet v2 y de un dataset AMFITRITE cuyas condiciones conviene revisar por separado antes de un despliegue de producto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sighmon/hab-tile-se2
- Código, split y evaluación: https://github.com/grok-sibot/hab-tile-se2
- Página del proyecto: https://grok-sibot.github.io/hab-tile-se2/
- Dataset AMFITRITE: https://huggingface.co/datasets/kostaspic/amfitrite-open-waters-hab-sentinel2
- Modelo base BigEarthNet v2: https://huggingface.co/BIFOLD-BigEarthNetv2-0/resnet18-s2-v0.2.0
- ResNet-18 Universal de AMFITRITE: https://huggingface.co/kostaspic/AMFITRITE-Sentinel2-HAB-Universal-ResNet18
- Perfil del autor: https://github.com/sighmon
