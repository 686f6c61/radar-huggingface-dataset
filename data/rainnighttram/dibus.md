# Rainnighttram/DIBUS

## Resumen

DIBUS (DINO for HKBUS) es un conjunto de modelos de segmentación de imagen entrenados específicamente para detectar personas y bolsos en el interior de autobuses de dos pisos de Hong Kong. El autor, Rainnighttram, publica tres variantes: dos basadas en el backbone DINOv3 de Meta AI (ViT-B/16 y ViT-S/16) con una cabeza de fusión U-Net, y una tercera basada en YOLO26n-seg de Ultralytics. La tarea es de segmentación semántica e de instancia con tres clases: `background`, `person` y `bag`.

El interés del modelo reside en su enfoque de entrenamiento: la mayor parte del dataset es sintético, generado con escenas de interior de autobús renderizadas en Blender, complementado con una pequeña proporción de imágenes reales (aproximadamente un 10 %). Este planteamiento es relevante para desarrolladores que necesiten resolver segmentación en dominios con escasez de datos reales etiquetados, ya que demuestra hasta qué punto un dataset sintético puede transferir a imágenes reales.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y sin licencia declarada. No es un modelo de lenguaje ni un modelo generativo: es un pipeline de visión por computador para segmentación, empaquetado en un repositorio de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-B/16 y ViT-S/16 con cabeza de fusión U-Net; YOLO26n-seg |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 1024 px en DINOv3 y 640 px en YOLO) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de segmentación de imagen) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,5 GB; la model card menciona checkpoints `.pt` para YOLO) |

## Arquitectura y entrenamiento

Las variantes DINOv3 emplean el backbone ViT de DINOv3 (`dinov3_vitb16` y `dinov3_vits16`) extrayendo características multiescala de los bloques del transformer `[2, 5, 8, 11]`, acoplado a una cabeza de segmentación U-Net con fusión. El fine-tuning descongela los últimos 12 bloques del transformer, con learning rate de `1e-5` para el backbone y `1e-3` para la cabeza, weight decay `1e-4`, 40 épocas, batch size 4, semilla 5627 y resolución de 1024 px con recorte que preserva el aspecto (`--nonsquare crop`). La función de pérdida combina entropía cruzada y Dice (`dice_weight = 1.0`) con pesos de clase `[0.317, 1.0, 3.374]` para `[background, person, bag]`, lo que sobrerrepresenta la clase `bag`.

El dataset de las variantes DINOv3 consta de 2.900 imágenes de entrenamiento (2.800 sintéticas y 100 reales) y 624 de validación (600 sintéticas y 24 reales), muestreadas con una proporción del 90 % sintético y 10 % real por época, con refuerzo de fotogramas con bolsos (`bag_boost = 1.0` para fotogramas con 400 o más píxeles de bolso). La variante YOLO26n-seg se entrena sobre un dataset ampliado de 4.430 imágenes de entrenamiento y 974 de validación (950 sintéticas y 24 reales), con conversión de máscaras por píxel a anotaciones poligonales YOLO-seg y muestreo ponderado por fuente (`0.45 / 0.25 / 0.20 / 0.10`). El entrenamiento de YOLO parte de `yolo26n-seg.pt` con `imgsz=640`, batch 32, 80 épocas, LR coseno, `overlap_mask=True`, `mask_ratio=4`, `mosaic=0.5` (`close_mosaic=15`), `degrees=10.0`, `flipud=0.0` y semilla 5627.

## Capacidades

- Segmentación semántica e de instancia de tres clases: `background`, `person` y `bag`.
- Detección y delimitación de personas en interiores de autobuses de dos pisos.
- Detección y delimitación de bolsos, incluyendo refuerzo específico de fotogramas con presencia de bolsos.
- Extracción de características multiescala mediante DINOv3 (bloques 2, 5, 8 y 11).
- Segmentación con resolución de entrada de 1024 px en las variantes DINOv3 y 640 px en YOLO26n-seg.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Monitorización de ocupación en autobuses de dos pisos: el modelo segmenta personas para estimar cuántos pasajeros hay por zona del vehículo, aprovechando la resolución de 1024 px de las variantes DINOv3 para separar pasajeros próximos entre sí.
- Detección de bolsos abandonados o mal ubicados: la clase `bag` permite identificar objetos en pasillos o asientos, con el refuerzo de clase aplicado durante el entrenamiento para reducir falsos negativos.
- Análisis de aforo y seguridad en transporte público: integración en cámaras de interior para generar métricas de ocupación en tiempo real, usando la variante YOLO26n-seg por su menor coste computacional a 640 px.
- Generación de datasets anotados: el pipeline sintético (Blender) combinado con imágenes reales sirve como plantilla para crear datasets de segmentación en otros dominios con pocos datos reales.
- Control de calidad en vídeo de vigilancia: segmentación por fotograma para auditar grabaciones y detectar presencia de personas o bolsos en zonas restringidas del autobús.
- Investigación en transferencia sim-to-real: las métricas publicadas (por ejemplo, `bag` con 0.9223 en validación sintética frente a 0.3460 en validación real en ViT-B/16) permiten estudiar la brecha entre dominio sintético y real.
- Prototipado de segmentación con backbone DINOv3: la combinación ViT + U-Net sirve como referencia para fine-tuning de DINOv3 en tareas de segmentación con datasets pequeños.

## Benchmarks y rendimiento

| Modelo | Conjunto | Persona | Bolso | fg-mIoU |
|---|---|---|---|---|
| DINOv3 ViT-B/16 (época 22) | Validación sintética | 0.9701 | 0.9223 | 0.9462 |
| DINOv3 ViT-B/16 (época 22) | Validación real | 0.8430 | 0.3460 | no disponible |
| DINOv3 ViT-B/16 (época 22) | Test real held-out (576×1024) | 0.838 | 0.613 | no disponible |
| DINOv3 ViT-S/16 (época 39) | Validación sintética | 0.9657 | 0.9009 | 0.9333 |
| DINOv3 ViT-S/16 (época 39) | Validación real | 0.8285 | 0.3489 | no disponible |
| YOLO26n-seg | Test real held-out (`conf=0.25`) | IoU 0.6374 | IoU 0.1677 | 0.4025 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un ViT-B/16 a 1024 px requiere típicamente más memoria que un ViT-S/16 o un YOLO26n-seg a 640 px, pero el autor no publica cifras.
- GPU recomendadas: no disponible. Las variantes DINOv3 a 1024 px se benefician de GPU con al menos 16-24 GB de VRAM; YOLO26n-seg a 640 px es la opción más ligera y probablemente ejecutable en GPU de consumo, aunque no se confirma en la model card.
- ¿Cabe en GPU de consumo? No confirmado por el autor; YOLO26n-seg es la variante con más probabilidades de encajar en tarjetas como RTX 3060 o superiores, pero no hay datos publicados.
- Opciones de despliegue: no disponible. El repositorio usa PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Resolución | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DIBUS ViT-B/16 | DINOv3 ViT-B/16 + U-Net | 1024 px | 3 | no disponible | Hugging Face (0 descargas) |
| DIBUS ViT-S/16 | DINOv3 ViT-S/16 + U-Net | 1024 px | 3 | no disponible | Hugging Face (0 descargas) |
| DIBUS YOLO26n-seg | YOLO26n-seg | 640 px | 3 | no disponible | Hugging Face (0 descargas) |

No se dispone de información sobre modelos comparables de segmentación específicos para interiores de autobús. Como alternativas genéricas de segmentación podrían considerarse SAM o Mask2Former, pero no se han proporcionado datos de rendimiento comparables en esta información.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se basa en un 90 % de imágenes sintéticas de interior de autobús de Hong Kong; el modelo puede generalizar mal a otros tipos de vehículo, interiores o condiciones de iluminación no representadas.
- Brecha sim-to-real notable: en validación real, el IoU de `bag` cae a 0.3460 (ViT-B/16) y 0.3489 (ViT-S/16), frente a más de 0.90 en sintético. En el test real held-out, YOLO26n-seg obtiene solo 0.1677 de IoU en bolso.
- Riesgo de falsos negativos en bolsos: la clase `bag` es la más débil en dominio real, pese al refuerzo de clase aplicado durante el entrenamiento.
- Limitación de dominio: el modelo está diseñado exclusivamente para interiores de autobuses de dos pisos; no se ha validado en otros entornos.
- Licencia no declarada: no se especifican términos de uso comercial, lo que impide asumir permisos de redistribución o uso en producción sin consultar al autor.
- Sin idiomas ni texto: no aplica para tareas de NLP.
- Sin datos de benchmarks comparativos con modelos de referencia: las métricas publicadas son internas del autor y no se han contrastado con terceros.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso o validación por parte de la comunidad.
- No se especifican formatos de pesos ni opciones de cuantización, lo que dificulta el despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rainnighttram/DIBUS
- DINOv3 (Meta AI): https://github.com/facebookresearch/dinov3
- YOLO26n-seg (Ultralytics): no se proporciona enlace directo en la información disponible.
