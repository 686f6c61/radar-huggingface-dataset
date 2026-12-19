# PBatch23888/immaculate-duplication

## Resumen

Immaculate Duplication es un repositorio de modelos ONNX publicado por PBatch23888 que contiene los dos modelos de embeddings de imagen utilizados por la librería Immaculate para la detección neuronal de imágenes casi duplicadas (`NearDuplicates(method="sscd")` y `NearDuplicates(method="sscd_distilled")`). No es un modelo generativo, sino un par de extractores de características visuales orientados a deduplicación y búsqueda por similitud.

El primer modelo, `sscd.onnx` (27,0 MiB), es una cuantización a int8 de `sscd_disc_mixup` de Meta, basado en ResNet-50. El segundo, `sscd_distilled.onnx` (3,4 MiB), es un estudiante MobileNetV4 Conv-S destilado a partir de SSCD sobre Conceptual Captions 3M, con pesos en fp16 y aritmética en fp32, aproximadamente 4 veces más rápido que `sscd`.

Ambos aceptan imágenes RGB de 8 bits de forma `(1, 224, 224, 3)` con la normalización de ImageNet plegada en el grafo y devuelven embeddings L2-normalizados de 512 dimensiones. Su relevancia radica en que ofrecen una alternativa ligera y desplegable en ONNX Runtime para pipelines de curación de datasets y control de duplicados sin depender de frameworks de deep learning pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `sscd.onnx`: ResNet-50 (SSCD, Self-Supervised Copy Detection). `sscd_distilled.onnx`: MobileNetV4 Conv-S |
| Parametros totales | No disponible (el repo indica solo tamaño de fichero: 27,0 MiB y 3,4 MiB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada fija de 224x224 píxeles) |
| Tipos de cuantizacion | `sscd.onnx`: int8 para ONNX Runtime. `sscd_distilled.onnx`: pesos fp16 con aritmética fp32 |
| Idiomas soportados | No aplica (modelo de visión independiente del idioma) |
| Licencia | MIT (repositorio); `sscd.onnx` deriva de pesos SSCD de Meta con licencia MIT; `sscd_distilled.onnx` parte de pesos MobileNetV4 Conv-S de `timm` con licencia Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`) |
| Dimension de embedding | 512, L2-normalizado |
| Entrada | Imagen RGB 8 bits, `(1, 224, 224, 3)`, normalización ImageNet incluida en el grafo |
| Libreria | ONNX Runtime (extra `immaculate[onnx]`) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

`sscd.onnx` corresponde a `sscd_disc_mixup`, el modelo de Self-Supervised Copy Detection de Meta, construido sobre una columna vertebral ResNet-50 y entrenado con el objetivo discriminativo de SSCD (aprendizaje de representaciones invariantes a transformaciones de copia). En este repositorio se distribuye cuantizado a int8 para su ejecución en ONNX Runtime.

`sscd_distilled.onnx` es un estudiante MobileNetV4 Conv-S inicializado con pesos preentrenados en ImageNet de la librería `timm` (Apache 2.0) y destilado a partir de SSCD (MIT) sobre Conceptual Captions 3M. El resultado se exporta con pesos en fp16 y operaciones en fp32, lo que reduce el tamaño a 3,4 MiB y multiplica por aproximadamente 4 la velocidad frente a `sscd`. No se detallan en la información disponible hiperparámetros de destilación, número de épocas ni composición exacta del conjunto de entrenamiento más allá de la mención a Conceptual Captions 3M.

## Capacidades

- Extracción de embeddings visuales de 512 dimensiones, L2-normalizados, para imágenes RGB de 224x224.
- Detección de imágenes casi duplicadas mediante similitud en el espacio de embeddings.
- Agrupación y clustering de imágenes por similitud (near-duplicate detection).
- Búsqueda de imágenes por similitud (image retrieval) mediante índices vectoriales.
- Ejecución en ONNX Runtime, con verificación de integridad por SHA-256 al descargar los modelos.
- Dos perfiles de rendimiento: `sscd` (mayor fidelidad, ResNet-50 int8) y `sscd_distilled` (más ligero y rápido, MobileNetV4 Conv-S).
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Curación de datasets de entrenamiento: detectar y eliminar imágenes casi duplicadas antes de entrenar modelos de visión, usando `NearDuplicates(method="sscd")` para mayor precisión o `sscd_distilled` cuando el volumen es muy alto y se prioriza velocidad.
- Control de duplicados en plataformas de contenidos: filtrar subidas repetidas o ligeramente modificadas (recortes, recompresiones, cambios de tamaño) comparando embeddings de 512 dimensiones contra un índice vectorial.
- Deduplicación de catálogos de producto: agrupar fichas con la misma fotografía tomada desde ángulos o con recortes distintos, aprovechando la invariancia de SSCD a transformaciones de copia.
- Moderación y detección de reutilización de imágenes: identificar imágenes recicladas en flujos de reportes o incidencias, con el modelo destilado para procesar lotes grandes en CPU.
- Pipelines de CI/CD de datos: integrar `find_issues` de Immaculate en una etapa de validación que falle el pipeline si aparecen duplicados por encima de un umbral de similitud.
- Indexación y búsqueda visual en archivos fotográficos: generar embeddings con `sscd_distilled` (3,4 MiB, ~4x más rápido) y almacenarlos en un índice vectorial para búsqueda por similitud en entornos con recursos limitados.
- Procesamiento en el borde o en CPU: el modelo destilado, con pesos fp16 y 3,4 MiB, permite ejecutar deduplicación en máquinas sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única referencia cuantitativa es la afirmación del autor de que `sscd_distilled.onnx` es aproximadamente 4 veces más rápido que `sscd.onnx`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por tamaño de fichero, `sscd.onnx` (27,0 MiB en int8) y `sscd_distilled.onnx` (3,4 MiB) son modelos muy pequeños; la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican. Cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT) es suficiente; el modelo destilado está pensado para ejecutarse también en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual, dado el tamaño reducido de ambos modelos.
- Opciones de despliegue: ONNX Runtime (vía `pip install "immaculate[onnx]"`), con ejecución en CPU o GPU según el proveedor de ejecución configurado.
- Latencia y throughput: no disponibles salvo la relación relativa de ~4x de velocidad de `sscd_distilled` frente a `sscd`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dimension de embedding | Tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| `sscd.onnx` (este repo) | ResNet-50 (SSCD), int8 | 512 | 27,0 MiB | MIT | Referencia de mayor fidelidad en el repo |
| `sscd_distilled.onnx` (este repo) | MobileNetV4 Conv-S destilado | 512 | 3,4 MiB | MIT (pesos base Apache 2.0) | ~4x más rápido que `sscd` |
| SSCD original de Meta (`sscd_disc_mixup`) | ResNet-50 | 512 | No disponible en esta ficha | MIT | Modelo docente del que derivan ambos |
| CLIP (ViT-B/32) | ViT | 512 | No disponible en esta ficha | MIT (según variante) | Embeddings multimodales imagen-texto; no optimizado para copia |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto ni admite prompts; su única salida son embeddings de 512 dimensiones.
- Entrada fija de 224x224 píxeles con normalización ImageNet plegada; no admite resoluciones arbitrarias sin preprocesado previo.
- La detección de duplicados depende de un umbral de similitud sobre embeddings; no se documentan en la información disponible valores recomendados ni curvas de precisión/recall.
- `sscd.onnx` está cuantizado a int8, lo que puede introducir una pérdida de precisión frente a los pesos originales en fp32; no se cuantifica dicha pérdida.
- `sscd_distilled.onnx` usa pesos fp16 con aritmética fp32; el autor no documenta métricas de fidelidad respecto al docente SSCD.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- La licencia MIT del repositorio convive con la licencia Apache 2.0 de los pesos base de MobileNetV4 en `timm`; conviene revisar ambas al redistribuir.
- No se documentan sesgos conocidos ni comportamiento en dominios fuera de Conceptual Captions 3M e ImageNet.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PBatch23888/immaculate-duplication
- Proyecto Immaculate en GitHub: https://github.com/Pbatch/Immaculate
- Ficheros de licencia citados en la model card: `SSCD_LICENSE` (incluido en el repositorio)
