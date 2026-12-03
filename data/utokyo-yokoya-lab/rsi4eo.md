# UTokyo-Yokoya-Lab/RSI4EO

## Resumen

RSI4EO es una colección de 16 modelos de teledetección y observación de la Tierra publicada por el laboratorio Yokoya de la Universidad de Tokio (UTokyo-Yokoya-Lab). Cada modelo resuelve una tarea concreta de Earth observation (segmentación semántica, segmentación de instancias, estéreo, nowcasting de precipitación, respuesta visual a preguntas y navegación aérea) y se distribuye como un paquete de inferencia autocontenido con pesos, código y verificador de integridad. El interés del proyecto no reside solo en los resultados, sino en el método: según el paper asociado (arXiv:2610.18845), los 16 modelos fueron construidos por un agente de código sin intervención humana, mediante un bucle de auto-mejora recursiva sobre un harness y un verificador sellado.

La mayoría de los modelos parten de encoders preentrenados de Meta, en concreto facebook/dinov2-large y facebook/dinov3-vitl16-pretrain-sat493m (este último especializado en imágenes satelitales). Los dos paquetes de LRS-GRO no entrenan pesos: son pipelines sin entrenamiento alrededor de un Qwen3-VL-8B congelado. El repositorio ocupa 74,5 GB y se organiza en una carpeta por modelo y tarea.

La relevancia actual es doble: por un lado, ofrece pesos listos para usar en 10 tareas de referencia con resultados que, según el autor, superan el estado del arte en las 10 y en cinco de ellas por más de 4 puntos; por otro, documenta un flujo de trabajo en el que un agente diseña, entrena y evalúa modelos de visión por satélite de forma autónoma, lo que resulta relevante para investigadores que estudien automatización de pipelines de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible de forma unificada; los modelos derivan de DINOv2-large y DINOv3 ViT-L/16 SAT-493M, con cabezas específicas por tarea (segmentación, estéreo, nowcasting, VLM) |
| Parámetros totales | No disponible (depende del modelo; los backbones ViT-L rondan los 300 M de parámetros, dato no confirmado en la información) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (los pipelines LRS-GRO usan Qwen3-VL-8B, multilingüe, pero el autor no detalla idiomas) |
| Licencia | rsi4eo-mixed (ver LICENSE.md); los modelos basados en DINOv3 incluyen LICENSE_DINOv3.md adicional |
| Formato de pesos | safetensors y joblib; paquetes con código de inferencia (`run.sh`) y SHA256SUMS |

## Arquitectura y entrenamiento

El repositorio agrupa 16 modelos con arquitecturas distintas según la tarea. Los backbones declarados son DINOv2-large (ViT) y DINOv3 ViT-L/16 preentrenado en SAT-493M, un corpus satelital de Meta; sobre ellos se añaden cabezas de tarea para segmentación semántica, segmentación de instancias, estimación de disparidad estéreo, nowcasting de precipitación, altura de dosel forestal, segmentación guiada por lenguaje y navegación aérea. Los dos pipelines de LRS-GRO son una excepción: no entrenan pesos y envuelven un Qwen3-VL-8B congelado en un flujo sin entrenamiento (training-free) para respuesta visual a preguntas.

Según la model card, todos los modelos excepto los dos LRS-GRO se reentrenaron desde cero en una única GPU con semillas fijas, usando recetas publicadas en el directorio `train/<folder>/` del repositorio de GitHub. El entrenamiento se realizó dentro de "Harbor task packages": el agente de código recibe un harness (qué puede usar) y un verificador sellado (qué cuenta como éxito) y mejora el modelo de forma recursiva sobre sus propias salidas. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición exacta de los datasets ni si hubo RLHF o DPO; para los modelos de visión estos últimos no aplican.

## Capacidades

- Segmentación semántica de cobertura terrestre (OpenEarthMap) en régimen completo y con pocas etiquetas.
- Segmentación de daño en edificios (BRIGHT) a partir de pares de imágenes.
- Segmentación de instancias de barcos (HRSID) con métrica mask AP.
- Clasificación de tipos de cultivo sobre series temporales (PASTIS).
- Regresión de altura de dosel forestal (Open-Canopy) con error en metros.
- Emparejamiento estéreo y estimación de disparidad (WHU-Stereo).
- Nowcasting de precipitación a partir de radar (SEVIR) con métrica CSI-M.
- Respuesta visual a preguntas sobre imágenes remotas (LRS-GRO) mediante pipeline training-free con Qwen3-VL-8B.
- Segmentación guiada por lenguaje natural (LaSeRS).
- Navegación aérea en entornos urbanos simulados (CityNav).
- Soporte de tool calling y agentes: no documentado para los modelos de visión; el proyecto en sí está construido por agentes, pero no se indica que los modelos expongan function calling.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Monitorización de cobertura terrestre a escala regional: el modelo `oem-full` genera mapas de uso del suelo con mIoU de 71,73 sobre OpenEarthMap; útil para actualizar cartografías con imágenes ópticas de alta resolución.
- Evaluación rápida de daños tras un desastre: `bright-full` segmenta edificios dañados a partir de pares antes/después con mIoU de 71,59, adecuado para triaje humanitario cuando hay imágenes pre y post evento.
- Detección de buques en puertos y aguas costeras: `hrsid-full` produce máscaras de instancia con mask AP de 68,51, aplicable a vigilancia marítima y control pesquero.
- Seguimiento de cultivos y apoyo a políticas agrarias: `pastis-full` clasifica tipos de cultivo sobre series temporales de Sentinel-2 con mIoU de 69,73, útil para estimación de superficies sembradas.
- Inventario forestal y carbono: `ocanopy-full` estima altura de dosel con MAE de 2,436 m, aprovechable en estudios de biomasa y deforestación.
- Predicción inmediata de lluvia: `sevir-full` genera nowcasts de precipitación con CSI-M de 47,60, aplicable a alertas meteorológicas a corto plazo.
- Búsqueda de imágenes por lenguaje natural: `lasers-full` segmenta regiones descritas en texto con gIoU de 79,67, útil en exploración de archivos satelitales.
- Navegación autónoma de drones en entornos urbanos: `citynav-full` alcanza una tasa de éxito del 62,47 % en CityNav, relevante para planificación de trayectorias aéreas.
- Escenarios con pocas etiquetas: las variantes `-few` permiten desplegar modelos con 6 teselas, 14 pares o 36 imágenes de entrenamiento, útiles cuando no hay presupuesto de anotación.

## Benchmarks y rendimiento

Resultados en test oculto de los pesos publicados, con la puntuación del modelo del paper entre paréntesis. Menor es mejor en MAE y D1.

| Tarea | Etiquetas | Métrica | Puntuación |
|---|---|---|---|
| OpenEarthMap cobertura terrestre | 6 teselas | mIoU | 60,14 (59,98) |
| OpenEarthMap cobertura terrestre | completas | mIoU | 71,73 (71,58) |
| BRIGHT daño en edificios | 14 pares | mIoU | 46,14 (49,42) |
| BRIGHT daño en edificios | completas | mIoU | 71,59 (71,56) |
| HRSID instancias de barcos | 36 imágenes | mask AP | 50,02 (50,18) |
| HRSID instancias de barcos | completas | mask AP | 68,51 (68,68) |
| PASTIS tipos de cultivo | 20 series | mIoU | 49,25 (50,13) |
| PASTIS tipos de cultivo | completas | mIoU | 69,73 (69,72) |
| Open-Canopy altura de dosel | 1.000 teselas | MAE (m) | 2,722 (2,723) |
| Open-Canopy altura de dosel | completas | MAE (m) | 2,436 (2,435) |
| WHU-Stereo disparidad | completas | D1 (%) | 8,83 (8,95) |
| SEVIR nowcasting | completas | CSI-M | 47,60 (47,61) |
| LRS-GRO QA (training-free) | 114 respuestas | accuracy | 65,76 (65,76) |
| LRS-GRO QA (training-free) | completas | accuracy | 65,74 (65,74) |
| LaSeRS segmentación por lenguaje | completas | gIoU | 79,67 (78,68) |
| CityNav navegación aérea | completas | SR (%) | 62,47 (62,38) |

No se proporcionan comparaciones numéricas con modelos de referencia distintos en la información disponible; el autor afirma que los modelos superan el estado del arte en las 10 tareas del paper, cinco de ellas por más de 4 puntos, pero sin tabla comparativa detallada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; cada model card individual indica el consumo de memoria de su modelo.
- GPU recomendadas: no especificadas; el autor indica que cada modelo se reentrenó en una única GPU con semillas fijas, sin detallar el modelo de GPU.
- Encoders externos: los modelos basados en DINOv3 requieren descargar facebook/dinov3-vitl16-pretrain-sat493m desde un repositorio con acceso restringido (aceptar licencia y usar token de lectura) y colocarlo en `/opt/checkpoints/`.
- Encoders adicionales: los pesos de torchvision y VMamba no están en Hugging Face; sus fuentes se indican en las model cards individuales.
- Despliegue: cada carpeta incluye un `run.sh` como punto de entrada de inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; cada model card individual reporta tiempo de inferencia y memoria de GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de teledetección (por ejemplo, variantes de Prithvi, SatMAE o segmentadores específicos), ni datos de parámetros y contexto de alternativas que permitan una tabla rigurosa.

## Limitaciones y advertencias

- Licencia `rsi4eo-mixed`: es una licencia compuesta que hay que revisar en LICENSE.md antes de cualquier uso comercial; los modelos derivados de DINOv3 añaden LICENSE_DINOv3.md con condiciones propias.
- El repositorio DINOv3 SAT-493M está restringido: hay que aceptar su licencia y usar token de lectura, lo que condiciona la reproducibilidad del despliegue.
- Los modelos están especializados por tarea: no son un modelo generalista y no se pueden reutilizar fuera de su dominio sin reentrenamiento.
- En las variantes `-few`, algunas puntuaciones caen respecto a las completas (por ejemplo, BRIGHT-few obtiene 46,14 frente a 71,59 en full; PASTIS-few 49,25 frente a 69,73), lo que refleja la sensibilidad a la escasez de etiquetas.
- Los pipelines LRS-GRO dependen de Qwen3-VL-8B congelado; su precisión (65,76) está acotada por ese modelo y no por un entrenamiento específico.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática; en tareas de QA visual sobre imágenes remotas existe riesgo de respuestas plausibles pero incorrectas.
- El tamaño total del repositorio (74,5 GB) exige planificar el almacenamiento y descargar solo las carpetas necesarias con `--include`.
- No se especifican requisitos de hardware ni latencias en la información agregada; hay que consultar cada model card antes de dimensionar producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UTokyo-Yokoya-Lab/RSI4EO
- Paper: https://arxiv.org/abs/2610.18845
- Código, recetas de entrenamiento y paquetes de tareas: https://github.com/Yokoya-Lab-UTokyo/RSI4EO
- Página del proyecto: https://yokoya-lab-utokyo.github.io/RSI4EO/
- Modelo base DINOv2-large: https://huggingface.co/facebook/dinov2-large
- Modelo base DINOv3 ViT-L/16 SAT-493M: https://huggingface.co/facebook/dinov3-vitl16-pretrain-sat493m
- README en chino: https://huggingface.co/UTokoya-Lab/RSI4EO/blob/main/README_zh.md (según la model card; la ruta indicada por el autor es https://huggingface.co/UTokyo-Yokoya-Lab/RSI4EO/blob/main/README_zh.md)
