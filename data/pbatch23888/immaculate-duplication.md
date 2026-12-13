# PBatch23888/immaculate-duplication

## Resumen

Immaculate Duplication es un repositorio de modelos ONNX publicado por PBatch23888 que proporciona los embeddings visuales utilizados por la librería Immaculate para la detección neuronal de imágenes casi duplicadas. No se trata de un modelo de lenguaje, sino de un par de codificadores de imagen que transforman una imagen RGB en un vector L2-normalizado de 512 dimensiones, sobre el que se aplica búsqueda por similitud para identificar duplicados o variantes de una misma imagen.

El repositorio contiene dos variantes: `sscd.onnx`, una cuantización int8 del modelo SSCD (Self-Supervised Copy Detection) de Meta basado en ResNet-50, y `sscd_distilled.onnx`, un MobileNetV4 Conv-S destilado a partir de SSCD sobre Conceptual Captions 3M, mucho más ligero y rápido. Ambos están pensados para ejecutarse con ONNX Runtime y se integran en Immaculate a través de los métodos `NearDuplicates(method="sscd")` y `NearDuplicates(method="sscd_distilled")`.

La relevancia actual del repositorio reside en que ofrece una solución empaquetada y verificada por SHA-256 para un problema recurrente en pipelines de datos: la deduplicación de conjuntos de imágenes a gran escala, tanto en la curación de datasets de entrenamiento como en la gestión de catálogos multimedia. El tamaño reducido del modelo destilado (unos 3,4 MB) permite ejecutarlo en CPU sin infraestructura especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSCD: ResNet-50 (CNN); SSCD destilado: MobileNetV4 Conv-S |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | int8 (sscd.onnx), fp16 con matemáticas fp32 (sscd_distilled.onnx) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Dimension de embedding | 512, L2-normalizado |
| Entrada | imagen RGB 8 bits, tensor (batch, H, W, 3), normalización ImageNet incluida en el grafo |
| Tamano de fichero | ~27 MB (sscd.onnx), ~3,4 MB (sscd_distilled.onnx) |
| Runtime | ONNX Runtime |

## Arquitectura y entrenamiento

`sscd.onnx` es una cuantización a int8 del modelo `sscd_disc_mixup` de Meta, un codificador basado en ResNet-50 entrenado con aprendizaje autosupervisado para detección de copias (copy detection), con la técnica de mixup en el entrenamiento de la variante discriminativa. La cuantización int8 reduce el tamaño y acelera la inferencia en ONNX Runtime manteniendo la dimensionalidad de salida de 512 dimensiones.

`sscd_distilled.onnx` parte de los pesos MobileNetV4 Conv-S preentrenados en ImageNet de la librería `timm` (licencia Apache 2.0) y se destila a partir de SSCD sobre el dataset Conceptual Captions 3M. Conserva los pesos en fp16 pero realiza las operaciones en fp32, y según el autor es aproximadamente cuatro veces más rápido que `sscd.onnx`. En ambos casos la normalización ImageNet está plegada dentro del grafo ONNX, de modo que el consumidor solo debe aportar la imagen RGB de 8 bits.

## Capacidades

- Extracción de embeddings visuales de 512 dimensiones L2-normalizados a partir de imágenes RGB.
- Detección de imágenes casi duplicadas mediante similitud entre embeddings (búsqueda vectorial).
- Detección de copias y transformaciones de imagen (recortes, reescalados, cambios de codificación) gracias al entrenamiento tipo copy detection de SSCD.
- Ejecución en CPU y GPU mediante ONNX Runtime.
- Verificación de integridad de los pesos por SHA-256 en la descarga automática de Immaculate.
- No soporta tool calling, agentes, texto ni modalidades distintas de la imagen.

## Casos de uso

- Curacion de datasets de entrenamiento: eliminar imágenes duplicadas o casi duplicadas de un corpus antes de entrenar modelos de visión, evitando fugas entre particiones de train y test. El embedding de 512 dimensiones permite indexar millones de imágenes con FAISS u otro motor de similitud.
- Deduplicación de catálogos de e-commerce: detectar el mismo producto fotografiado desde ángulos o resoluciones distintas para consolidar fichas de producto y evitar listados redundantes.
- Moderación de contenido en plataformas: identificar reenvíos de una misma imagen prohibida aunque se hayan aplicado recortes o recompresiones, usando la variante int8 de SSCD por su mayor robustez.
- Gestión de bibliotecas de activos digitales: agrupar fotos repetidas en un DAM (digital asset management) y ahorrar almacenamiento, desplegando el modelo destilado en CPU por su bajo coste.
- Filtrado de resultados en motores de búsqueda visual: eliminar resultados redundantes de una consulta por imagen antes de presentarlos al usuario.
- Investigación en procedencia de imágenes: comparar una imagen sospechosa contra un archivo de referencia para detectar reutilización, aprovechando la naturaleza de copy detection de SSCD.
- Pipelines de scraping a gran escala: deduplicar imágenes descargadas en streaming con el modelo destilado, que por su tamaño (3,4 MB) y velocidad encaja en workers de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que `sscd_distilled.onnx` es aproximadamente cuatro veces más rápido que `sscd.onnx`, sin cifras absolutas de latencia ni métricas de recuperación (por ejemplo, mAP en DISC21 u otros conjuntos de copy detection).

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo int8 ocupa ~27 MB y el destilado ~3,4 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 1 GB libre.
- GPU recomendadas: cualquier GPU moderna; para lotes grandes conviene una A100, H100 o RTX 4090, aunque el modelo no las aprovecha intensivamente por su tamano.
- GPU de consumo: cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en iGPU.
- CPU: ambos modelos funcionan en CPU con ONNX Runtime; el destilado es la opción preferida para despliegues sin GPU.
- Opciones de despliegue: ONNX Runtime (principal), integración directa con la librería Immaculate (`pip install "immaculate[onnx]"`), exportación a otros runtimes compatibles con ONNX si se requiere.
- Latencia y throughput: no disponibles en cifras absolutas; solo se conoce la relación aproximada de 4× a favor del modelo destilado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dimension de embedding | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Immaculate Duplication (sscd.onnx) | ResNet-50 SSCD int8 | 512 | ~27 MB | MIT | ONNX en HF |
| Immaculate Duplication (sscd_distilled.onnx) | MobileNetV4 Conv-S destilado | 512 | ~3,4 MB | MIT | ONNX en HF |
| SSCD original (Meta) | ResNet-50 | 512 | ~100 MB (fp32) | MIT | Repositorio oficial de Meta |
| CLIP ViT-B/32 (como extractor) | Transformer ViT | 512 | ~350 MB (fp32) | MIT | HF, múltiples formatos |

La comparación con CLIP es orientativa: CLIP está optimizado para alineación texto-imagen y no para copy detection, por lo que su rendimiento en duplicados cercanos suele ser inferior al de SSCD. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta instrucciones ni razonamiento; cualquier uso fuera de extracción de embeddings de imagen es inadecuado.
- La detección de duplicados depende del umbral de similitud elegido por el usuario; no se documentan umbrales recomendados ni calibración.
- El modelo destilado puede perder recall frente a SSCD completo en transformaciones agresivas (rotaciones fuertes, oclusiones), al haberse comprimido en una arquitectura mucho menor.
- La cuantización int8 de `sscd.onnx` puede introducir una ligera degradación en la calidad de los embeddings respecto al modelo fp32 original; no se cuantifica en la model card.
- No hay información sobre sesgos demográficos o de contenido de los embeddings; como todo modelo de visión, puede comportarse de forma desigual en dominios alejados de los datos de entrenamiento (Conceptual Captions, ImageNet).
- Riesgo de falsos positivos en imágenes visualmente similares pero semánticamente distintas (por ejemplo, productos parecidos de marcas diferentes).
- Licencia MIT permite uso comercial, pero el usuario debe verificar las licencias de los componentes subyacentes (timm MobileNetV4 Apache 2.0, SSCD MIT) al redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PBatch23888/immaculate-duplication
- Repositorio de Immaculate en GitHub: https://github.com/Pbatch/Immaculate
- Modelo SSCD original de Meta (referencia): no disponible en la información proporcionada
- Librería timm (MobileNetV4): no disponible en la información proporcionada
- ONNX Runtime: no disponible en la información proporcionada
