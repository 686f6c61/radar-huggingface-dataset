# saa938/presonance-generalist-vision-v1

## Resumen

Presonance generalist vision v1 es un codificador de imágenes (image encoder) publicado por el usuario saa938 bajo el paraguas del proyecto Presonance. No entrena ningún backbone propio: combina de forma fija y ponderada las representaciones de dos modelos públicos ya existentes, EVA (BAAI) y DINOv3 (Meta), para producir un vector de 4.352 dimensiones pensado para tareas de extracción de características, clustering y recuperación imagen-imagen. El pipeline declarado en Hugging Face es `image-feature-extraction`.

La relevancia del modelo es acotada y muy específica: propone una mezcla global de características con pesos fijos (75% EVA en la proyección previa, 12,5% para el CLS de DINOv3 y 12,5% para el promedio de parches de DINOv3) y la evalúa sobre tareas nativas de MTEB 2.27.14, con resultados ligeramente superiores en varias de ellas a los controles independientes. No es un modelo generativo ni multimodal: no produce texto, no razona y no tiene modo de conversación.

La ficha debe leerse con cautela. El autor declara explícitamente exposición supervisada a nueve datasets de desarrollo (FER2013, Caltech101, OxfordPets, OxfordFlowers, DTD, CIFAR10, STL10, EuroSAT y GTSRB) y reconoce que la superposición con el preentrenamiento de los backbones no se ha auditado por completo, lo que limita cualquier lectura de los números como rendimiento generalizado. La licencia es de investigación no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla fija de dos backbones transformer de visión (EVA + DINOv3), sin pesos neuronales actualizados |
| Parámetros totales | 5.191.066.368 parámetros preentrenados únicos |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantización | No disponible; la inferencia cualificada usa FP32 con autocast BF16 y TF32 |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | `presonance-research-code-and-upstream-backbone-terms` (investigación no comercial; se mantienen los términos MIT de EVA y los términos personalizados de DINOv3) |
| Formato de pesos | No se distribuyen pesos; el codificador descarga dos checkpoints upstream fijados y verifica tamaño en bytes y SHA256. Checkpoints totales de unos 20,8 GB |
| Dimensión de salida | 4.352 dimensiones (vector unitario, similitud por producto escalar) |
| Pipeline | `image-feature-extraction` |
| Librería | transformers (con `custom_code`) |

## Arquitectura y entrenamiento

El modelo no entrena nada. Es una composición determinista de dos codificadores visuales públicos: EVA, cuyas características de preproyección aportan el 75% del peso cuadrático del vector, y DINOv3, cuyos resúmenes CLS y promedio de parches aportan un 12,5% cada uno. La combinación es fija para todas las tareas. La selección de la mezcla global se hizo con holdouts de vecino más cercano extraídos únicamente de las particiones TRAIN de los nueve datasets citados, que el autor reconoce como exposición supervisada explícita de desarrollo.

La innovación es, por tanto, metodológica más que arquitectónica: un esquema de ponderación y evaluación con controles, réplicas exactas y auditoría independiente de las asignaciones guardadas. El autor documenta 24 evaluaciones con recuento independiente, 12 réplicas de control exactas y un estudio suplementario de 75 ajustes predeclarados sobre cinco semillas, con 15 réplicas bit a bit de las asignaciones originales de la semilla 42. El resultado oficial se mantiene en la semilla 42 nativa; no se selecciona la mejor semilla. La conversión de DINOv3 en timm usa periodos RoPE en float32, distintos de la implementación original de Meta, y el autor no reclama paridad numérica con ella.

## Capacidades

- Extracción de embeddings de imagen de 4.352 dimensiones, normalizados a longitud unitaria.
- Clustering de imágenes por similitud de producto escalar (tareas de clustering evaluadas en MTEB 2.27.14).
- Recuperación imagen-imagen (image-to-image retrieval).
- Registro por similitud dot sobre vectores unitarios.
- Procesamiento por lotes: tamaño de lote del llamante de 64, con micro-lotes de 32 para EVA y de 64 para DINOv3.
- Ejecución con un solo backbone en GPU a la vez, lo que reduce el pico de memoria frente a cargar ambos simultáneamente.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión-lenguaje, audio ni modo thinking.

## Casos de uso

- Clustering de catálogos de imágenes: agrupar productos, fotos de inventario o imágenes de archivo por similitud visual usando los vectores de 4.352 dimensiones y un algoritmo de clustering sobre producto escalar. Es adecuado porque el modelo está evaluado precisamente en tareas de clustering con NMI.
- Deduplicación y near-duplicate detection en repositorios de imágenes: calcular embeddings por lotes de 64 imágenes y buscar vecinos cercanos para marcar duplicados o casi duplicados. El autor reporta 2.283 marcas de casi-coincidencia sin confirmar en RP2k, lo que conviene tener en cuenta como limitación de precisión.
- Búsqueda visual inversa (image-to-image retrieval) en bases de imágenes de producto o patrimonio: indexar los vectores unitarios y consultar por similitud dot. El modelo reporta NDCG@10 de 0,27075 en NIGHTS y hit rate@1 de 0,75452 en RP2k.
- Etiquetado y organización semiautomática de datasets de investigación: generar características para agrupar imágenes no etiquetadas antes de una revisión humana, aprovechando que el pipeline es de extracción de características y no requiere entrenamiento adicional.
- Construcción de líneas base reproducibles para investigación en representaciones visuales: el repositorio incluye configuración, metadatos de cualificación y JSON de resultados estándar, y el codificador reproduce bit a bit las características de las 24.076 imágenes nativas del benchmark, lo que facilita la replicación.
- Filtrado previo en pipelines de visión industrial o teledetección: usar los embeddings como entrada a un clasificador ligero posterior (kNN, regresión logística) para tareas de agrupación gruesa antes de un modelo más costoso. Encaja por su naturaleza de extractor congelado y su licencia de investigación.
- Auditoría de sesgo y cobertura en colecciones de imágenes: comparar distribuciones de embeddings entre subconjuntos para detectar desequilibrios, siempre dentro del marco de uso no comercial que impone la licencia.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre tareas nativas de MTEB 2.27.14, comparados con el mejor publicado capturado y con controles propios:

| Tarea | Métrica | Puntuación | Mejor publicado capturado |
|---|---|---:|---:|
| ImageNetDog15Clustering | NMI | 0,941262 | 0,926296 |
| TinyImageNetClustering | NMI | 0,856737 | 0,835825 |
| ImageNet10Clustering | NMI | 0,938975 | 0,990890 (pérdida retenida) |
| CIFAR100Clustering | NMI | 0,903893 | 0,895129 |
| NIGHTSI2IRetrieval | NDCG@10 | 0,27075 | 0,26591 |
| RP2kI2IRetrieval | Hit rate@1 | 0,75452 | 0,73744 |

El autor advierte que la NMI mide acuerdo entre clústeres y categorías de referencia, no precisión de clasificación ni inteligencia emocional, y que se trata de un seguimiento retrospectivo sobre tareas ya vistas. La ganancia ajustada en Dog15 frente al CLS de DINOv3 por sí solo es incierta; las ganancias en TinyImageNet frente a los controles actuales tienen intervalos condicionales positivos. En el estudio de cinco semillas, la mezcla superó a la mezcla anterior en las cinco semillas para Dog15 y TinyImageNet, y al CLS de DINOv3 en cuatro de cinco para Dog15 y en las cinco para TinyImageNet. La mezcla anterior casi empata en NIGHTS y puntúa más alto en la semilla oficial de CIFAR100 (0,912198). No se han publicado resultados de benchmarks en la información disponible más allá de estos.

## Requisitos de hardware

- VRAM: pico de asignación CUDA de 18,29 GB en la cualificación con 64 imágenes. Los checkpoints suman unos 20,8 GB en disco.
- RAM de CPU: el autor indica que se requiere "RAM de CPU y memoria de GPU sustanciales"; no se especifica una cifra concreta.
- GPU recomendadas: H100 para la reproducción completa (552,47 segundos para las 24.076 imágenes nativas). No se documentan pruebas en A100, RTX 4090 ni otras GPU.
- GPU de consumo: no hay datos publicados sobre si cabe en RTX 4090 u otras tarjetas de consumo. Dado el pico de 18,29 GB y la carga secuencial de backbones, una GPU de 24 GB podría ser viable, pero no está verificado en la información disponible.
- Despliegue: el autor cualifica la inferencia con CUDA, parámetros FP32, autocast BF16 y TF32, timm 1.0.22, PyTorch 2.6.0, torchvision 0.21.0, numpy 2.2.6, Pillow 11.3.0 y safetensors 0.8.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de visión de este tipo).
- Latencia y throughput: la reproducción completa de 24.076 imágenes más 64 imágenes de referencia TRAIN tomó 552,47 segundos en una H100, sin entrenamiento ni selección de modelo. No se publican cifras de latencia por imagen ni de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Presonance generalist vision v1 | 5.191.066.368 (dos backbones) | No aplica | Embeddings de imagen, clustering, retrieval | Investigación no comercial, con términos upstream | Hugging Face, 82 descargas |
| DINOv3 (CLS standalone) | No disponible en la información | No aplica | Embeddings de imagen | Términos personalizados de Meta | Público vía Meta/timm |
| EVA (BAAI) | No disponible en la información | No aplica | Embeddings de imagen | MIT | Público vía BAAI |
| Mezcla fija anterior de Presonance | No disponible en la información | No aplica | Embeddings de imagen | No disponible | Uso interno del autor |

La comparación directa con DINOv3 y EVA solo puede hacerse de forma cualitativa: el modelo de esta ficha los envuelve y los pondera, y el autor reporta ventajas condicionales frente a ambos controles en algunas tareas y empates o pérdidas en otras. No hay datos públicos suficientes para comparar con alternativas como CLIP, SigLIP u otros codificadores visuales de propósito general.

## Limitaciones y advertencias

- Exposición supervisada a nueve datasets de desarrollo (FER2013, Caltech101, OxfordPets, OxfordFlowers, DTD, CIFAR10, STL10, EuroSAT, GTSRB): los resultados no deben interpretarse como rendimiento en datos completamente no vistos.
- Superposición con el preentrenamiento de los backbones no auditada por completo, según el propio autor.
- Los resultados de clustering de objetos no establecen inteligencia emocional general, precisión cerebral, inyección cerebral durante el razonamiento ni reproducción personalizada de EmoMind; el autor lo declara explícitamente.
- La NMI no es precisión de clasificación; no debe citarse como tal.
- Sin paridad numérica con la implementación original de DINOv3 de Meta debido al uso de periodos RoPE en float32 en la conversión de timm.
- Licencia de investigación no comercial: el uso comercial requiere revisar los términos de Presonance, el MIT de EVA y los términos personalizados de DINOv3 (ver NOTICE y DINOv3_LICENSE.md en el repositorio).
- El repositorio no contiene imágenes, etiquetas, predicciones, registros de entrenamiento ni copias de los checkpoints; la descarga de los backbones upstream es obligatoria y verificada por SHA256.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en tareas de near-duplicate y de agrupaciones incorrectas cuando las categorías no son equivalentes (el autor señala que la robustez por grupo de clases de RP2k no está disponible porque la relevancia no es una relación de equivalencia de clases).
- Sin soporte multilingüe ni de texto: cualquier caso de uso que requiera lenguaje natural queda fuera del alcance del modelo.
- Los enlaces de benchmark, aceptación y rankings públicos son hitos separados; las ventajas locales no implican que la fila del modelo esté ya publicada en los rankings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saa938/presonance-generalist-vision-v1
- EVA (BAAI), backbone upstream: no disponible en la información proporcionada
- DINOv3 (Meta), backbone upstream: no disponible en la información proporcionada
- timm (contribuidores de la conversión DINOv3): no disponible en la información proporcionada
- MTEB 2.27.14 (marco de evaluación): no disponible en la información proporcionada
- Repositorio de código, configuración y QUALIFICATION.json: incluido en el repositorio de Hugging Face del modelo
