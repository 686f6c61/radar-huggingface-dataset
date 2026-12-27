# Yehuda-Rubin/OpenAerial-SAR-T-Classifier

## Resumen

OpenAerial-SAR-T-Classifier es un modelo de clasificación de imágenes de radar de apertura sintética (SAR) desarrollado por Yehuda Rubin (OpenAerialAI). Toma un parche de dos bandas (VV y VH en decibelios) procedente de Sentinel-1 y lo asigna a una de diez clases de cobertura terrestre del conjunto EuroSAT-SAR: AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River y SeaLake.

El modelo es el resultado de un ajuste fino del backbone SAR-T (familia ConvNeXt) sobre datos de Sentinel-1, con una cabeza lineal entrenada específicamente para clasificación. Con 4.835.866 parámetros, está pensado para integrarse directamente en el pipeline `image-classification` de Transformers sin módulos personalizados ni código remoto. Su relevancia radica en que ofrece una alternativa ligera y reproducible para tareas de cartografía y monitorización de cobertura terrestre con datos SAR, un dominio históricamente menos cubierto por los modelos preentrenados de visión estándar.

El checkpoint incluye el backbone ConvNeXt y el clasificador ajustado, junto con un procesador de imagen que gestiona el redimensionado a 224×224 y la normalización por canal. La evaluación reportada alcanza un 85,44 % de precisión top-1 sobre 5.400 ejemplos de test de EuroSAT-SAR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (backbone SAR-T) con cabeza lineal de clasificación |
| Parametros totales | 4.835.866 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (entrada de imagen de 2×64×64 píxeles, redimensionada a 224×224) |
| Tipos de cuantizacion | No disponible (safetensors en punto flotante; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (clasificación de imágenes, sin capacidades de texto) |
| Licencia | CC BY 4.0 (pesos); Apache 2.0 (código) |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ConvNeXt de la familia SAR-T, adaptado para imágenes de radar Sentinel-1. La arquitectura transforma el backbone original de timm al formato nativo `ConvNextForImageClassification` de Transformers: los pesos congelados del backbone SAR-T se mapean a la implementación de Transformers, la normalización se traslada al procesador de imagen y se ajusta una nueva cabeza lineal. El resultado es un modelo que solo hace pooling de la etapa final (etapa 384), a diferencia del clasificador original de timm, que utilizaba las dos últimas etapas (576).

El entrenamiento del clasificador se realizó sobre el conjunto EuroSAT-SAR (con el split por defecto de TorchGeo), usando 16.200 ejemplos de entrenamiento para seleccionar el parámetro de regularización C y 5.400 ejemplos de validación, y posteriormente se reajustó sobre los 21.600 ejemplos combinados. Los 5.400 ejemplos de test se excluyeron del ajuste y de la selección. No se documenta el número de tokens ni el uso de RLHF o DPO, ya que se trata de un modelo de visión, no de lenguaje.

## Capacidades

- Clasificación de parches SAR de Sentinel-1 en diez clases de cobertura terrestre (AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River, SeaLake).
- Entrada de dos bandas (VV y VH) en decibelios, con backscatter calibrado, en un array float32 de forma (2, 64, 64) con píxeles de 10 m.
- Integración directa con el pipeline `image-classification` de Transformers (versión 5.17.0) y soporte de entrada NumPy directa.
- Procesamiento automático de redimensionado a 224×224 y normalización por canal.
- Soporte de lotes (lista de arrays) y ranking de etiquetas por puntuación softmax (`top_k`).
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Monitorización de cobertura terrestre a escala regional: el modelo clasifica parches Sentinel-1 en un mosaico para generar mapas de uso del suelo en zonas con cobertura nubosa frecuente, donde la óptica es insuficiente y el SAR de Sentinel-1 ofrece observación continua.
- Detección de cambios tras inundaciones o eventos extremos: al clasificar la clase River y SeaLake frente a otras clases, permite identificar superficies de agua y comparar con inventarios previos para estimar extensión de inundaciones.
- Inventario de infraestructuras y superficies artificiales: las clases Highway, Industrial y Residential permiten identificar áreas construidas y viales en entornos donde la imagen óptica no está disponible.
- Agricultura y seguimiento de cultivos: las clases AnnualCrop y PermanentCrop sirven para distinguir tipos de cultivo a partir de la respuesta SAR, útil en sistemas de seguimiento de parcelas en regiones tropicales o con cobertura persistente.
- Control forestal y gestión de masas arbóreas: la clase Forest permite apoyar inventarios y detección de deforestación cuando se dispone de series temporales Sentinel-1.
- Clasificación rápida en pipeline de producción: al ser un modelo de 4,8 M de parámetros con el pipeline estándar de Transformers, se puede integrar en flujos de procesamiento de GeoTIFF con rasterio y desplegar en CPU o GPU para lotes masivos.
- Etiquetado asistido de datasets: puede generar etiquetas preliminares sobre nuevos parches SAR para acelerar la curación de datos de entrenamiento antes de la revisión humana.

## Benchmarks y rendimiento

| Version | Features | Correct on EuroSAT-SAR | Top-1 accuracy |
|---|---|---:|---:|
| Transformers pipeline (main) | Final stage, 384 | 4.614 / 5.400 | 85,44 % |
| Original timm classifier | Last two stages, 576 | 4.620 / 5.400 | 85,56 % |

Los resultados son autodeclarados sobre un split previamente estudiado. El autor indica que el modelo seleccionó C sobre 5.400 ejemplos de validación tras entrenar con 16.200 ejemplos y luego reajustó sobre los 21.600 ejemplos combinados; los 5.400 ejemplos de test se excluyeron del ajuste y selección. El fichero `results.json` del repositorio contiene la matriz de confusión y las puntuaciones de validación. La evaluación espacial del encoder utilizó un clasificador diferente.

## Requisitos de hardware

- Parámetros totales de 4,84 M: el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo actual, así como en CPU.
- VRAM estimada para inferencia: por debajo de 1 GB en punto flotante estándar (no se publican cifras oficiales de VRAM).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4090, A100, H100 y similares, además de en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier modelo, dado su tamaño reducido.
- Opciones de despliegue: pipeline `image-classification` de Transformers (versión 5.17.0 probada); se requiere `torch`, `torchvision` y `rasterio` para leer GeoTIFF. El autor menciona compatibilidad con el endpoint estándar de Hugging Face (`endpoints_compatible`). No se documentan soporte explícito para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAerial-SAR-T-Classifier (este) | 4,84 M | Parche SAR 2×64×64 (redimensionado a 224×224) | 85,44 % top-1 (EuroSAT-SAR) | CC BY 4.0 (pesos) / Apache 2.0 (código) | Hugging Face |
| Clasificador timm original (misma checkpoint, revisión previa) | 4,84 M | Parche SAR 2×64×64 | 85,56 % top-1 (EuroSAT-SAR) | CC BY 4.0 (pesos) / Apache 2.0 (código) | Hugging Face (revisión 967a23b) |
| Otros clasificadores SAR de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- Escenas mixtas, datos ausentes, otras regiones, sensores, resoluciones o niveles de procesamiento pueden producir resultados poco fiables.
- Las puntuaciones pueden estar sobreconfiadas, según advierte el propio autor.
- El modelo no puede localizar objetos ni delimitar fronteras de agua; cada decisión cubre el parche completo.
- La evaluación se realizó sobre un split previamente estudiado y no establece transferencia geográfica.
- La entrada debe ser backscatter calibrado en decibelios con orden VV, VH; pasar directamente una ruta al pipeline puede activar decodificación RGB y perder las mediciones de radar.
- No son adecuados: previsualizaciones RGB, potencia lineal, señales de radar brutas ni widgets de subida de imagen ordinarios.
- Debe comprobarse la cobertura válida del parche y la ausencia de píxeles `nodata` o no finitos.
- Se recomienda usar Transformers 5.17.0 para entrada NumPy directa.
- La cabeza lineal se ajustó sobre EuroSAT-SAR con el split de TorchGeo; puede no generalizar bien a otros sensores o resoluciones.
- Licencia CC BY 4.0 para pesos: permite uso comercial con atribución; el código está bajo Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yehuda-Rubin/OpenAerial-SAR-T-Classifier
- Modelo base: https://huggingface.co/Yehuda-Rubin/OpenAerial-SAR-T
- Clasificador timm original (revisión 967a23b): https://huggingface.co/Yehuda-Rubin/OpenAerial-SAR-T-Classifier/tree/967a23b433870f465fda837569178f8f1b2ae06a
- README de la revisión original: https://huggingface.co/Yehuda-Rubin/OpenAerial-SAR-T-Classifier/blob/967a23b433870f465fda837569178f8f1b2ae06a/README.md
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset EuroSAT-SAR: https://huggingface.co/datasets/wangyi111/EuroSAT-SAR
- Dataset SSL4EO-S12-v1.1: https://huggingface.co/datasets/embed2scale/SSL4EO-S12-v1.1
