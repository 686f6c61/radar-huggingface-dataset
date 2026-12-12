# YTang/DINOSAR

## Resumen

DINOSAR es una familia de codificadores ViT preentrenados de forma autosupervisada sobre imágenes SAR (radar de apertura sintética) de un solo canal. Lo desarrolla YTang y se publica junto al artículo *DINOSAR: Large-Scale SAR Self-Supervised Pretraining with Content-Aware View Construction*, aceptado en el *International Journal of Digital Earth* (IJDE). El modelo resuelve el problema de la escasez de anotaciones en teledetección SAR: en lugar de depender de etiquetas, aprende representaciones transferibles mediante autodestilación profesor–estudiante.

La innovación principal es la estrategia Content-Aware Multi-Crop (CAMC), que construye vistas globales y locales a partir de un mapa de contenido estructural derivado de respuestas de gradiente de razón multiescala, equilibrando contenido de dispersión informativo, proximidad a anclas y diversidad de cobertura. El preentrenamiento combina destilación DINO a nivel de imagen, destilación iBOT a nivel de parche y regularización KoLeo.

Se liberan dos checkpoints: ViT-S/16 (dimensión CLS 384) y ViT-B/16 (dimensión CLS 768), ambos entrenados 60 épocas sobre UniSAR-7M, un corpus de 7.047.666 muestras SAR. La arquitectura es compatible con DINOv3, con entradas de un canal, RoPE y cuatro tokens de registro. El repo ocupa 0,5 GB y está pensado para extracción de características y inicialización de tareas posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (S/16 y B/16) compatible con DINOv3, autodestilación profesor–estudiante, RoPE y 4 tokens de registro |
| Parametros totales | no disponible (repo de 0,5 GB; ViT-S/16 y ViT-B/16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (encoder de visión; entrada 224 x 224, patch 16) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (metadatos del modelo; la tarea es visión, no texto) |
| Licencia | no disponible (el autor indica que la declaración de licencia de los pesos está pendiente) |
| Formato de pesos | `.pth` (state dict de PyTorch, solo backbone del teacher) |

## Arquitectura y entrenamiento

Los backbones son Vision Transformers con entrada de un solo canal, tamaño de parche 16, embeddings posicionales rotatorios (RoPE) y cuatro tokens de registro, siguiendo la arquitectura compatible con DINOv3 bajo una receta de autodestilación de una sola etapa. El profesor procesa las vistas globales y el estudiante todas las vistas; el profesor se actualiza por media móvil exponencial (EMA) del estudiante. Los objetivos combinan destilación DINO a nivel de imagen, destilación iBOT a nivel de parche y regularización KoLeo, con normalización Sinkhorn–Knopp en los objetivos del profesor y softmax en las predicciones del estudiante.

El preentrenamiento usa UniSAR-7M (7.047.666 muestras SAR) durante 60 épocas. El ViT-S/16 alcanza el paso 330.360 con batch efectivo 1280 y el ViT-B/16 el paso 275.340 con batch efectivo 1536. La construcción de vistas CAMC deriva mapas de contenido estructural de respuestas de gradiente de razón multiescala y muestrea vistas equilibrando contenido de dispersión, proximidad a anclas y diversidad de cobertura. Los archivos publicados contienen únicamente los state dicts del backbone del teacher, sin cabezas de proyección ni estados del optimizador, por lo que no permiten reanudar el entrenamiento exacto.

## Capacidades

- Extracción de características globales de imagen SAR mediante el token CLS (`x_norm_clstoken`).
- Extracción de características espaciales densas por parche (`x_norm_patchtokens`), útiles para segmentación y detección.
- Inicialización de backbones para ajuste fino en clasificación, detección, segmentación y recuperación imagen–texto.
- Aprendizaje autosupervisado sin etiquetas, lo que permite aprovechar corpus SAR no anotados.
- Procesamiento de imágenes SAR de un solo canal con preprocesado específico (escala de grises, resize preservando relación de aspecto, padding a cero hasta 224 x 224, normalización con media 0,219 y desviación 0,220).
- No es un modelo generativo: no hay generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No incluye capacidades multimodales ni de audio.

## Casos de uso

- Clasificación de escenas SAR: usar el token CLS como entrada a un clasificador lineal o MLP ligero entrenado con pocas etiquetas, aprovechando que el backbone ya ha aprendido representaciones discriminativas del corpus UniSAR-7M.
- Segmentación semántica de imágenes SAR: alimentar los tokens de parche a una cabeza de segmentación (por ejemplo, decodificador tipo UPerNet) para delimitar agua, cultivos, infraestructura urbana o zonas inundadas.
- Detección de objetos sobre SAR: inicializar el backbone de un detector (por ejemplo, Faster R-CNN o DETR adaptado a un canal) y ajustar con anotaciones de barcos, vehículos o edificios.
- Recuperación imagen–texto en teledetección: congelar el encoder y entrenar una proyección conjunta con un encoder de texto para búsqueda semántica sobre archivos SAR.
- Preetiquetado y muestreo activo: extraer embeddings de un archivo SAR no anotado y agruparlos para seleccionar las muestras más informativas que revisar manualmente, reduciendo el coste de anotación.
- Monitorización de cambios: comparar características de parche entre adquisiciones SAR de la misma zona en fechas distintas para detectar cambios estructurales en superficie.
- Control de calidad del corpus: detectar duplicados o imágenes anómalas en un archivo SAR calculando distancias entre embeddings CLS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño de los backbones (ViT-S/16 y ViT-B/16) la inferencia en FP32 a 224 x 224 es viable en GPUs de consumo, aunque no se publican cifras concretas.
- GPU recomendadas: no disponible. Por tamaño, un ViT-B/16 cabe con holgura en RTX 3090, RTX 4090, A100 y H100; un ViT-S/16 cabe en GPUs de gama media.
- Cabe en GPU de consumo: previsiblemente sí para ambos checkpoints, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La carga se realiza con el paquete Python `dinosar` (`load_backbone_from_config`) y `huggingface_hub`; no requiere `AutoModel` de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DINOSAR (ViT-S/16, ViT-B/16) | ViT DINOv3-compatible, 1 canal, RoPE, 4 registros | no disponible | 224 x 224, patch 16 | Autosupervisado, UniSAR-7M (7,05 M muestras), 60 épocas | no disponible (pendiente) | Hugging Face, pesos `.pth` |
| DINOv3 (Meta) | ViT, 3 canales | no disponible | no disponible | Autosupervisado a gran escala en imágenes naturales | no disponible | Pesos públicos |
| Otros encoders SAR autosupervisados | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no declarada: el autor indica que la declaración de licencia de los pesos está pendiente, por lo que no se puede confirmar el uso comercial.
- Los pesos son solo el backbone del teacher; no incluyen cabezas de proyección ni estados del optimizador, así que no sirven para reanudar el entrenamiento exacto.
- No son detectores, segmentadores ni modelos imagen–texto completos: requieren cabezas específicas, anotaciones y protocolos de entrenamiento.
- El preprocesado es estricto (un canal, escala de grises, resize con padding a 224 x 224, normalización con media 0,219 y desviación 0,220); usar otras estadísticas degrada las representaciones.
- Las estadísticas de normalización describen la representación de imagen preparada, no mediciones SAR complejas en bruto.
- Las tareas de predicción densa tienen sus propios protocolos de preprocesado documentados en el código compañero.
- No hay datos publicados de sesgos, robustez ante distintas bandas, polarizaciones o resoluciones SAR, ni de rendimiento fuera del dominio UniSAR-7M.
- El modelo no es generativo y no soporta texto, tool calling ni agentes; los metadatos de idioma (`en`) no implican capacidades lingüísticas.
- Sin benchmarks públicos, no es posible validar el rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YTang/DINOSAR
- Dataset UniSAR-7M: https://huggingface.co/datasets/YTang/UniSAR-7M
- Página del proyecto: https://ehehe.cn/DINOSAR/
- Artículo (DOI): https://doi.org/10.1080/17538947.2026.2757416
- Repositorio de código compañero: `DINOSAR_official/DINOSAR` (referenciado en la model card, sin URL directa disponible)
