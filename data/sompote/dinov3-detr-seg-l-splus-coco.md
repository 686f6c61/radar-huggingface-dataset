# Sompote/DinoV3-DETR-Seg-L-splus-coco

## Resumen

DinoV3-DETR-Seg-L-splus-coco es un modelo de segmentación de instancias sobre imágenes desarrollado por el usuario Sompote, que combina el codificador DINOv3 ViT-S+/16 de Meta con la arquitectura de decodificador y cabezal de máscaras de RF-DETR Seg-L. Está entrenado sobre COCO 2017 a 672 píxeles y devuelve cajas delimitadoras, máscaras booleanas y etiquetas de categoría COCO (90 clases). El modelo tiene 42,42 millones de parámetros almacenados en fp32 y se distribuye como checkpoint PyTorch (.pth) de aproximadamente 170 MB.

El modelo es relevante como ejemplo de reutilización de un codificador de propósito general (DINOv3 ViT-S+) dentro de un pipeline DETR de segmentación, con un coste de entrenamiento modesto (60 épocas en una única RTX 5090, unos 63 minutos por época). No obstante, el propio autor advierte que no iguala a RF-DETR-Seg-L: el mejor checkpoint queda unos 3,86 mask AP por debajo según la evaluación del bucle de entrenamiento y 1,39 mask AP por debajo según pycocotools. Es, por tanto, un modelo experimental y no un sustituto directo de RF-DETR-Seg-L.

La ficha se basa únicamente en la información disponible en la model card y los metadatos de Hugging Face; no se han publicado datos adicionales sobre latencia, sesgos o evaluación fuera de COCO val2017.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR con decodificador RF-DETR Seg-L (5 capas de decodificador, 200 queries, 2 ventanas de atención) y codificador DINOv3 ViT-S+/16 con ventanas (`dinov3_windowed_splus`) |
| Parametros totales | 42,42 M (almacenados en fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada 672 px, parches de 16 px, rejilla 42 x 42) |
| Tipos de cuantizacion | No disponible (checkpoint en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | dinov3-license (licencia propia de DINOv3 de Meta) |
| Formato de pesos | PyTorch `.pth` (clave `model`, solo pesos de inferencia, sin estado del optimizador) |

## Arquitectura y entrenamiento

El modelo sigue el esquema DETR para segmentación de instancias: un codificador visual extrae características de la imagen y un decodificador con 200 queries produce cajas, etiquetas y máscaras. El codificador es DINOv3 ViT-S+/16 (`dinov3_windowed_splus`, 28,69 M de parámetros) con atención ventaneada; el decodificador y el cabezal de máscaras provienen de RF-DETR Seg-L COCO (`rf-detr-seg-large.pt`, descartando los tensores del codificador original). La entrada se procesa a 672 px con parches de 16 px, lo que da una rejilla de 42 x 42 parches, equivalente a la de RF-DETR-Seg-L a 504 px con parches de 12 px. No se aplican parches de arquitectura.

El entrenamiento se realizó sobre COCO train2017 y se evaluó en val2017 durante 60 épocas, con batch efectivo de 16 (8 x acumulación de gradiente 2), learning rate de 1e-4 para el decodificador y 1,5e-4 para el codificador (layer decay 0,8), weight decay 1e-4, decaimiento x0,1 en la época 50, EMA con decaimiento 0,993 y precisión mixta (AMP). La aumentación es la por defecto del repositorio (multi-escala por batch). No se usó destilación. El entrenamiento se ejecutó en una RTX 5090, con unos 63 minutos por época, y se reanudó una vez desde el checkpoint de la época 34 tras un fallo por límite de RAM del entorno (se pasó a 8 workers no persistentes sin cambiar batch, schedule ni número de épocas).

## Capacidades

- Detección de objetos: devuelve cajas delimitadoras en formato xyxy (píxeles) y puntuaciones de confianza.
- Segmentación de instancias: genera máscaras booleanas por instancia, además de las cajas.
- Clasificación en categorías COCO: las etiquetas son identificadores de categoría COCO (90 clases).
- Umbral de confianza configurable en inferencia (`threshold`, por ejemplo 0,5).
- Evaluación integrada contra anotaciones COCO mediante el script `eval` del repositorio.
- Inferencia en GPU (CUDA) mediante el cargador del repositorio o la API regular `DinoV3DETRSegLarge`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni visión más allá de la segmentación de imágenes.

## Casos de uso

- Análisis de imágenes médicas o biológicas: el modelo puede segmentar instancias (células, lesiones, estructuras) en imágenes de 672 px, siempre que las categorías de interés se mapeen a las 90 clases COCO o se reentrene el cabezal; su tamaño de 42 M parámetros permite ejecutarlo en una GPU de gama media.
- Automatización de inventario y logística: detección y segmentación de objetos en escenas de almacén o estanterías, usando las cajas y máscaras para contar y localizar productos; la resolución de 672 px da una rejilla de 42 x 42 parches adecuada para objetos de tamaño medio.
- Preprocesado para pipelines de visión: generar máscaras de instancias como entrada para modelos posteriores (reconocimiento, seguimiento, reconstrucción) en lugar de usar detectores más pesados.
- Investigación en arquitecturas DETR: el modelo sirve como referencia reproducible para estudiar el efecto de sustituir el codificador de RF-DETR por DINOv3 ViT-S+, con código, configuración y métricas por época publicados.
- Prototipado rápido en entornos con recursos limitados: al ocupar unos 170 MB en fp32 y 42 M de parámetros, cabe en GPUs de consumo y permite iterar sobre umbrales, resoluciones y postprocesado sin infraestructura de gran escala.
- Evaluación comparativa de segmentación: el script `eval` con pycocotools permite reproducir métricas (box AP, mask AP, mask AP50) y comparar contra RF-DETR-Seg-S/L en el mismo protocolo.
- Docencia y formación: ejemplo completo de entrenamiento DETR con EMA, AMP y reanudación de checkpoints, documentado con `training_config.json` y `metrics.csv`.

## Benchmarks y rendimiento

COCO val2017 (5.000 imágenes), pesos EMA. "Trainer" es la evaluación del bucle de entrenamiento (`metrics.csv`, `val/ema_*`); "pycocotools" es `seglarge_splus.py eval` (redimensionado cuadrado a 672, top 100 pares query-clase, máscaras reescaladas a la imagen original).

| Modelo | Fichero | Evaluación | Box AP | Mask AP | Mask AP50 |
|---|---|---|---|---|---|
| Este modelo, mejor época 25 | `checkpoint_best_total.pth` | trainer | 52,54 | 43,24 | 67,42 |
| Este modelo, mejor época 25 | `checkpoint_best_total.pth` | pycocotools | 52,37 | 45,71 | 68,50 |
| Este modelo, época final 59 | `last_ema.pth` | trainer | 52,23 | 42,82 | 67,07 |
| Este modelo, época final 59 | `last_ema.pth` | pycocotools | 52,11 | 45,27 | 68,12 |
| RF-DETR-Seg-L (publicado), 504 px | — | publicado | no comparado aquí | 47,1 | 70,5 |

Según las cifras del trainer, el mejor checkpoint queda 3,86 mask AP y 3,08 mask AP50 por detrás de RF-DETR-Seg-L; según pycocotools, 1,39 mask AP y 2,00 mask AP50 por detrás. Las cifras de RF-DETR-Seg-L son las publicadas y no se remidieron con los scripts del autor. El protocolo pycocotools es la comparación más homogénea: con el mismo protocolo, el checkpoint publicado de RF-DETR-Seg-S obtuvo 42,96 mask AP frente a los 43,1 reportados. La precisión alcanzó su máximo alrededor de la época 25 y decayó hasta el decaimiento de learning rate en la época 50. `checkpoint_best_total.pth` se seleccionó por mask AP de validación, por lo que su puntuación es ligeramente optimista. No se ha medido la latencia y solo se ha evaluado en COCO val2017.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 42,42 M de parámetros en fp32 (unos 170 MB de pesos) más activaciones a 672 px, se estima un consumo moderado (del orden de 1-2 GB en fp32), aunque el autor no publica mediciones.
- GPU recomendadas: el entrenamiento se realizó en una RTX 5090; para inferencia se documenta el uso de CUDA (`device="cuda"`) sin especificar modelo de GPU.
- GPU de consumo: por el tamaño de pesos (170 MB) y la arquitectura, es previsible que quepa en GPUs de consumo con al menos 4-6 GB de VRAM, pero no hay datos confirmados.
- Opciones de despliegue: carga mediante el repositorio GitHub `Sompote/DinoV3-DETR` (script `seglarge_splus.py`) o la API `DinoV3DETRSegLarge` con `pretrain_weights="checkpoint_best_total.pth"`. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no medidos (el autor indica explícitamente "Latency has not been measured").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Mask AP (COCO val2017) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DinoV3-DETR-Seg-L-splus-coco (este modelo) | 42,42 M | 672 px, parches 16 px, rejilla 42 x 42 | 45,71 (pycocotools) / 43,24 (trainer) | dinov3-license | Hugging Face (Sompote) |
| RF-DETR-Seg-L (publicado) | No disponible | 504 px, parches 12 px, rejilla 42 x 42 | 47,1 (publicado), AP50 70,5 | No disponible en la información | Publicado por el autor de RF-DETR |
| RF-DETR-Seg-S (publicado) | No disponible | No disponible | 43,1 reportado; 42,96 con pycocotools | No disponible en la información | Publicado por el autor de RF-DETR |
| DINOv3 ViT-S+/16 (codificador base) | 28,69 M | No aplica (codificador) | No aplica | dinov3-license | Hugging Face (facebook) |

La comparación directa más relevante es con RF-DETR-Seg-L, del que este modelo hereda el decodificador y el cabezal de máscaras; el autor indica que no lo iguala (1,39 mask AP por debajo en pycocotools). Frente a RF-DETR-Seg-S, el resultado es ligeramente superior en el mismo protocolo (45,71 frente a 42,96 mask AP), aunque con arquitecturas y resoluciones distintas.

## Limitaciones y advertencias

- Rendimiento inferior a RF-DETR-Seg-L: 1,39 mask AP por debajo en pycocotools y 3,86 mask AP por debajo en la evaluación del trainer; no debe presentarse como equivalente.
- Sobreajuste y deriva: la precisión máxima se alcanza en la época 25 y decae hasta la época 50; el checkpoint final es peor que el mejor.
- Sesgo de selección: `checkpoint_best_total.pth` se eligió por mask AP de validación, por lo que su puntuación en val2017 es ligeramente optimista.
- Evaluación limitada: solo se ha evaluado en COCO val2017; no hay datos de generalización a otros dominios ni de latencia.
- Licencia restrictiva: `dinov3-license` de Meta; es necesario revisar sus términos antes de cualquier uso comercial, ya que no es una licencia permisiva estándar (Apache/MIT).
- Etiquetas fijas: las salidas son identificadores de categoría COCO (90 clases); para otras categorías hay que reentrenar el cabezal.
- Sin cuantizaciones publicadas: solo se distribuye fp32; no hay versiones GGUF, int8 ni ONNX.
- Reproducibilidad del entrenamiento: el run se reanudó tras un fallo por límite de RAM y cambió el número de workers del data loader, aunque sin alterar batch, schedule ni épocas.
- Sin información sobre sesgos demográficos, robustez ante imágenes fuera de distribución o comportamiento con imágenes de resolución muy distinta a 672 px.
- Riesgo de alucinación en el sentido de detecciones falsas: como todo DETR, puede producir cajas y máscaras con confianza alta sobre objetos inexistentes; se recomienda calibrar el umbral `threshold` por caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sompote/DinoV3-DETR-Seg-L-splus-coco
- Codificador base DINOv3 ViT-S+/16: https://huggingface.co/facebook/dinov3-vits16plus-pretrain-lvd1689m
- Repositorio de código: https://github.com/Sompote/DinoV3-DETR
- Script de carga y evaluación: `experiments/seglarge_splus/seglarge_splus.py` dentro del repositorio anterior
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Dataset COCO: https://cocodataset.org/
