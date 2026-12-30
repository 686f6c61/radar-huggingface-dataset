# OIST-MLDS-Unit/phijepa-vitb16

## Resumen

PhiJEPA ViT-B/16 es un codificador visual auto-supervisado desarrollado por OIST-MLDS-Unit dentro del marco PhiJEPA, una variante de Simple I-JEPA (Joint Embedding Predictive Architecture) que anade vistas corrompidas y dos etapas de prediccion en el espacio latente. El modelo se publica como un ViT-B/16 de 86 millones de parametros en el codificador, preentrenado sobre ImageNet-1K (solo imagenes de entrenamiento, sin etiquetas) durante 400 epocas a 224 px.

Su relevancia radica en que mejora de forma medible a I-JEPA y DSeq-JEPA en tareas de segmentacion y clasificacion con caracteristicas congeladas, manteniendo el coste de un ViT-B/16. El repositorio incluye tanto el codificador EMA teacher (el usado en todas las evaluaciones) como el checkpoint completo con codificador estudiante, teacher, predictor CA3 y cabeza CA1. El pipeline declarado es extraccion de caracteristicas de imagen y la libreria es PyTorch puro (PyTorch y torchvision).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) con encoder JEPA, predictor CA3 de 1 bloque y cabeza CA1 (MLP token-wise) |
| Parametros totales | 86M en el codificador ViT-B/16; el checkpoint completo incluye estudiante, teacher, predictor y CA1 (no se detalla el total exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen; cualquier resolucion divisible por 16, entrenado a 224 px) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | oist-license (other), enlace en https://github.com/oist/PhiJEPA/blob/main/LICENSE |
| Formato de pesos | PyTorch .pth (state_dict con claves "model" y "config") |
| Tarea (pipeline) | image-feature-extraction |
| Tamano del repositorio | 1.1 GB |
| Fecha de creacion | 2026-12-27 |
| Fecha de actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

PhiJEPA parte de Simple I-JEPA, un JEPA de un solo codificador, y le anade dos mecanismos. Primero, el estudiante codifica un contexto disperso de la imagen (25 % de los parches) bajo una corrupcion fotometrica aleatoria. Segundo, el predictor CA3 predice los tokens del teacher EMA de los parches objetivo bajo una corrupcion independiente, y la cabeza CA1, un MLP token-wise de dos capas con anchura oculta 2048, mapea cada prediccion de CA3 a los tokens del teacher correspondientes a la imagen limpia.

El preentrenamiento usa ImageNet-1K (solo imagenes de entrenamiento) a 224 px con RandomResizedCrop(0.2, 1) y flip horizontal, durante 400 epocas con 40 de warm-up y decaimiento coseno. El batch efectivo es de 8192 (512 × 4 de acumulacion × 4 GPU), con AdamW (betas 0.9 y 0.95), weight decay 0.1, clipping de gradiente 3.0 y learning rate base 1.5e-4 (peak 4.8e-3). El momentum del teacher sigue 0.99 / 0.999 / 0.9999 en la primera mitad, tercer cuarto y ultimo cuarto de las actualizaciones. La corrupcion se aplica con probabilidad p = 1 y el peso de la perdida CA1 es 0.5. El entrenamiento se ejecuto en 4 × H100 con autocast bf16 (predictor en fp32). El ViT-B/16 usa 12 bloques y anchura 768; el predictor tiene 1 bloque y 16 cabezas.

## Capacidades

- Extraccion de caracteristicas visuales densas y globales: devuelve tokens de parche de dimension 768 tras la LayerNorm final.
- Aprendizaje auto-supervisado sin etiquetas: util para representaciones reutilizables en tareas descendentes.
- Segmentacion lineal con caracteristicas congeladas sobre VOC y ADE20K.
- Clasificacion con attentive probe sobre ImageNet-1K.
- Soporte de resolucion variable: cualquier imagen con dimensiones divisibles por 16.
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues, vision-lenguaje ni audio.

## Casos de uso

- Extraccion de características para clasificacion de imagenes: congelar el codificador y entrenar una sonda ligera (attentive probe o regresion logistica) sobre los tokens de parche para tareas de clasificacion con pocas etiquetas.
- Segmentacion semantica lineal: congelar el codificador y entrenar una cabeza lineal con BatchNorm sobre caracteristicas de imagen completa a 448 px, como en los resultados de VOC y ADE20K.
- Recuperacion de imagenes por similitud: usar los tokens de parche o un pooling de los mismos como embedding para busqueda visual por vecino mas cercano en catalogos de producto o bancos de imagenes.
- Preentrenamiento base para modelos de mundo visual: el modelo esta disenado explicitamente para representaciones robustas usadas como entrada de world models en aprendizaje por refuerzo o planificacion.
- Etiquetado asistido y clustering no supervisado: agrupar imagenes no etiquetadas en colecciones cientificas (por ejemplo, datasets de biologia o sensores remotos) usando los embeddings antes de anotar manualmente.
- Deteccion y analisis con bajo presupuesto de anotacion: entrenar cabezas ligeras sobre las caracteristicas congeladas para tareas de vision en dominios donde obtener miles de etiquetas es caro.
- Integracion en pipelines de datos: procesar lotes de imagenes en PyTorch puro (sin dependencias de modelos de lenguaje) para generar features offline que alimenten clasificadores posteriores.

## Benchmarks y rendimiento

Resultados con caracteristicas congeladas del ultimo bloque, segun el paper. VOC y ADE20K: segmentacion lineal (BatchNorm + cabeza lineal) sobre caracteristicas de imagen completa a 448 px, mIoU en validacion. ImageNet: attentive probe, top-1.

| Modelo | Preentrenamiento | VOC mIoU | ADE20K mIoU | ImageNet attentive (%) |
|---|---|---|---|---|
| PhiJEPA ViT-B/16 (este modelo) | 400 ep., 1 bloque predictor | 69.3 | 30.7 | 75.6 |
| PhiJEPA ViT-L/16 | 400 ep., 4 bloques predictor | 74.7 | 35.4 | 79.1 |
| PhiJEPA ViT-H/16 | 400 ep., 4 bloques predictor | 75.9 | 36.7 | 80.5 |
| I-JEPA ViT-B/16 | reentrenado con codigo oficial, 600 ep. | 61.4 | 25.4 | 73.7 |
| DSeq-JEPA ViT-B/16 | checkpoint publico, 600 ep. | 63.8 | 28.3 | 75.8 |

## Requisitos de hardware

- Inferencia del codificador ViT-B/16 (86M parametros, float32): aproximadamente 0,35 GB de pesos; con activaciones a 224 px y lotes pequenos, cabe holgadamente en GPUs de consumo de 8 GB o mas.
- Checkpoint completo (estudiante, teacher, predictor y CA1): 742 MB en float32; cabe en GPUs de consumo como RTX 3060/4060 de 12 GB o superiores.
- Entrenamiento: el paper uso 4 × H100 con batch efectivo 8192; no se reportan tiempos de entrenamiento ni latencia/throughput de inferencia.
- Despliegue: el codigo oficial requiere solo PyTorch y torchvision; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un codificador visual).
- No se proporcionan datos de latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros (encoder) | Contexto / entrada | VOC mIoU | ADE20K mIoU | ImageNet attentive (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| PhiJEPA ViT-B/16 | 86M | imagen, divisible por 16 (224 px entrenamiento) | 69.3 | 30.7 | 75.6 | oist-license | Hugging Face (este repo) |
| I-JEPA ViT-B/16 | 86M (ViT-B/16) | imagen | 61.4 | 25.4 | 73.7 | no disponible en la informacion | reentrenado por los autores para la comparativa |
| DSeq-JEPA ViT-B/16 | 86M (ViT-B/16) | imagen | 63.8 | 28.3 | 75.8 | no disponible en la informacion | checkpoint publico |
| PhiJEPA ViT-L/16 | no detallado (ViT-L/16) | imagen | 74.7 | 35.4 | 79.1 | oist-license | Hugging Face (OIST-MLDS-Unit/phijepa-vitl16) |
| PhiJEPA ViT-H/16 | no detallado (ViT-H/16) | imagen | 75.9 | 36.7 | 80.5 | oist-license | Hugging Face (OIST-MLDS-Unit/phijepa-vith16) |

## Limitaciones y advertencias

- Alucinacion no aplica en el sentido generativo, pero las representaciones pueden degradarse fuera de la distribucion de ImageNet-1K (dominios medicos, satelite, etc.).
- Sesgos: hereda los sesgos de ImageNet-1K en cuanto a composicion de clases y demografia de las imagenes de entrenamiento.
- No soporta texto ni idiomas; es exclusivamente un codificador visual.
- La licencia oist-license (other) debe revisarse antes de uso comercial; ademas, los pesos se entrenaron con ImageNet-1K, por lo que los usuarios deben cumplir tambien los terminos de acceso de ImageNet.
- La entrada debe tener dimensiones divisibles por 16; los resultados publicados corresponden a evaluaciones a 448 px con caracteristicas congeladas, no a fine-tuning completo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El checkpoint corresponde a la epoca 399 del run del paper; no se publican variantes cuantizadas ni conversiones a otros formatos.

## Enlaces

- Hugging Face: https://huggingface.co/OIST-MLDS-Unit/phijepa-vitb16
- Paper (arXiv): https://arxiv.org/abs/2611.27516
- Codigo: https://github.com/oist/PhiJEPA
- Licencia: https://github.com/oist/PhiJEPA/blob/main/LICENSE
- Otros tamanos: https://huggingface.co/OIST-MLDS-Unit/phijepa-vitl16 y https://huggingface.co/OIST-MLDS-Unit/phijepa-vith16
