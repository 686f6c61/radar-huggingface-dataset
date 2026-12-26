# Vergissme/yolo26m-anime-person-seg

## Resumen

YOLO26m Person v1 es un modelo de segmentación de instancias derivado de Ultralytics YOLO26m-seg, afinado por el usuario Vergissme para extraer una máscara binaria independiente por cada personaje en ilustraciones de anime. Resuelve el problema de que el modelo base, entrenado con datos fotográficos, apenas segmenta correctamente siluetas de personajes de anime: sobre 220 imágenes de validación de anime, el modelo afinado alcanza 72,67 % de mask AP frente al 20,33 % del YOLO26m-seg original. La clase única `0 person` cubre la silueta completa del personaje, incluida la ropa, y tanto el entrenamiento como la inferencia usan un tamaño de imagen de 1024 píxeles. Es relevante porque demuestra que un fine-tuning específico de dominio con un backbone YOLO26 de tamaño medio (M) recupera una capacidad (detección de personajes en estilo anime) que el modelo genérico de Ultralytics no cubre, con un checkpoint de 0,1 GB que se ejecuta en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m-seg (Ultralytics), segmentación de instancias de una sola etapa con cabeza de máscaras; backbone CNN |
| Parametros totales | no disponible (tamaño M de la familia YOLO26; valor numérico no publicado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión; tamaño de entrada fijado a imgsz=1024) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidad de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), fichero `yolo26m-person-v1-seg.pt` con SHA-256 publicado |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics/YOLO26 (la etiqueta del repo indica `base_model:finetune:Ultralytics/YOLO26` y la model card lo describe como fine-tuning de YOLO26m-seg). Es un detector-segmentador de instancias de una etapa que predice cajas y máscaras por instancia mediante una cabeza de segmentación; el checkpoint resultante ocupa 0,1 GB. No se especifican en la información disponible el número de capas, canales, ni la arquitectura interna del backbone.

Sobre el entrenamiento, la model card enlaza documentación externa (TRAINING.md) pero no detalla el número de tokens o imágenes de entrenamiento ni la composición del dataset más allá de indicar que el split de validación de ilustraciones comparte fuente con los datos de entrenamiento. No se menciona uso de RLHF, DPO ni técnicas de refuerzo (son irrelevantes para un modelo de visión). Se aplica una sola clase `person` que representa la silueta completa del personaje, incluida la ropa. El autor recomienda filtrar máscaras duplicadas en inferencia (`--dedupe` en su exportador), dado que el modelo puede emitir máscaras solapadas con IoU ≥ 0,90.

## Capacidades

- Segmentación de instancias de personajes en ilustraciones de anime, emitiendo una máscara binaria por personaje.
- Detección de la silueta completa, incluyendo ropa, cabello, calzado y accesorios del personaje.
- Manejo aceptable de escenas con múltiples personajes: en 154 ilustraciones multicarácter, 113 produjeron exactamente una máscara correcta por personaje sin extras a IoU ≥ 0,50, elevándose a 122 al aplicar filtrado de duplicados.
- Salida de máscaras separadas por instancia y cajas delimitadoras (formato estándar de Ultralytics), exportables a PNG binario a resolución completa.
- Uso en CPU o GPU mediante la librería `ultralytics==8.4.52`.
- No dispone de capacidades de texto, tool calling, agentes, visión general ni audio: es un modelo puramente de visión para segmentación.
- Soporte multilingüe no aplicable.

## Casos de uso

- Limpieza de fondos y recorte de personajes en ilustraciones: el modelo devuelve una máscara binaria por personaje, ideal para pipelines de preparación de sprites o fondos transparentes en catálogos de arte.
- Extracción de sprites para videojuegos o animación 2D: separar cada personaje de una escena con varios protagonistas permite generar assets individuales y composiciones a partir de una sola ilustración.
- Indexación y etiquetado de bases de datos de fan-art: el clasificador de instancias permite contar personajes, recortarlos y alimentar un buscador visual con metadatos por personaje.
- Preprocesado para pipelines de image-to-image o imagen a vídeo: en aplicaciones de animación o generación de fondos, la máscara de personaje sirve para inpainting, control de composición o cambio de fondo por personaje.
- Moderación y filtrado de contenido en plataformas de ilustración: detectar presencia y número de personajes en imágenes para etiquetado o revisión, con la advertencia de que el AP es moderado y requiere umbral de confianza ajustado (0,30 por defecto en el ejemplo).
- Estudio de fine-tuning de dominio en YOLO: el repo incluye código de entrenamiento, exportador y benchmarks, útil como referencia para adaptar un YOLO26 a un dominio visual específico y medir el delta de mask AP frente al modelo base.
- Generación de assets para merchandising o stickers: máscaras por personaje listas para impresión o etiquetado en campañas de productos derivados.

## Benchmarks y rendimiento

| Split | Imágenes | Stock YOLO26m-seg AP | Person v1 AP |
|---|---:|---:|---:|
| Validación anime | 220 | 20,33 % | **72,67 %** |
| Validación fotos | 308 | **55,38 %** | 51,53 % |
| Test de fotos separado | 45 | **56,81 %** | 45,48 % |

Mask AP promedio sobre umbrales de IoU de 0,50 a 0,95 en pasos de 0,05, partiendo de confianza 0,05; las predicciones no se filtran para el AP. El ejemplo generado por el proyecto se excluyó de la evaluación. El split de ilustraciones comparte fuente con datos de entrenamiento, por lo que el 72,67 % debe interpretarse como rendimiento dentro del dominio y no como generalización a ilustraciones ajenas. En fotografía general el modelo original es mejor en ambos splits.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; el autor ejecuta el ejemplo en CPU (`device="cpu"`), y el checkpoint es de 0,1 GB, por lo que la huella es pequeña y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con ≥4-6 GB de VRAM debería ejecutar imgsz=1024; GPU de datacenter (A100, H100) y consumer (RTX 4090, 3080, etc.) son válidas. El autor no publica cifras específicas.
- Cabe en consumer GPU: sí, previsiblemente en GTX/RTX de gama media; la inferencia en CPU funciona, lo que sugiere requisitos modestos.
- Opciones de despliegue: librería `ultralytics` (Python), exportador propio del proyecto (`export.py` en el repo de GitHub), y formatos estándar de Ultralytics (no se enumeran cuantizaciones específicas en la información).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26m Person v1 (este) | M (família YOLO26, número no publicado) | imgsz=1024 | 72,67 % AP anime; 51,53 % AP fotos | AGPL-3.0 | HF + GitHub |
| Ultralytics YOLO26m-seg (stock) | M | imgsz=1024 | 20,33 % AP anime; 55,38 % AP fotos | AGPL-3.0 (Ultralytics) | HF |
| Otros segmentadores de anime | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparador documentado en la información proporcionada es el YOLO26m-seg original, sobre el que se mejoró el AP en anime a costa de 3,85-11,33 puntos de AP en fotografía según el split.

## Limitaciones y advertencias

- Sesgo y sobreajuste al dominio anime: el modelo se entrenó específicamente con ilustraciones y pierde 3,85 puntos de AP en validación de fotos y 11,33 en el test separado de fotos respecto al modelo base; no se recomienda para fotografía general.
- Fuga de datos en evaluación: el split de validación de ilustraciones comparte fuente con datos de entrenamiento, por lo que 72,67 % AP puede sobreestimar la generalización real a ilustraciones ajenas.
- Duplicados de máscaras: en personajes múltiples puede emitir máscaras solapadas (en el ejemplo, dos máscaras con 99,95 % de IoU); es necesario filtrar duplicados (IoU ≥ 0,90) para obtener una máscara por personaje.
- Riesgo de detección: en 41 de 154 ilustraciones multicarácter el resultado no fue exactamente una máscara correcta por personaje sin extras a IoU ≥ 0,50; el autor recomienda revisar umbral de confianza (0,30 en el ejemplo).
- Licencia AGPL-3.0: obliga a liberar el código que use el modelo en red o el propio modelo modificado; no es adecuada para productos propietarios sin evaluación legal.
- Restricciones de datos: las imágenes y anotaciones de terceros usadas en entrenamiento no se distribuyen y retienen sus propios términos.
- Idiomas no aplicables; limitaciones de contexto no aplicables al ser un modelo de visión.
- No se han publicado resultados de benchmarks comparativos adicionales (COCO, etc.) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vergissme/yolo26m-anime-person-seg
- Versión en chino de la model card: https://huggingface.co/Vergissme/yolo26m-anime-person-seg/blob/main/README.zh-CN.md
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Licencia: https://huggingface.co/Vergissme/yolo26m-anime-person-seg/blob/main/LICENSE
- Notificación de atribución y cambios: https://huggingface.co/Vergissme/yolo26m-anime-person-seg/blob/main/NOTICE.md
- SHA-256: https://huggingface.co/Vergissme/yolo26m-anime-person-seg/blob/main/SHA256SUMS
- Repositorio GitHub del proyecto: https://github.com/wang1415926/yolo26-person-wearing/tree/v1.0.0-rc.1
- Entrenamiento y validación: https://github.com/wang1415926/yolo26-person-wearing/blob/v1.0.0-rc.1/TRAINING.md
- Release de GitHub: https://github.com/wang1415926/yolo26-person-wearing/releases/tag/v1.0.0-rc.1
- Exportador: https://github.com/wang1415926/yolo26-person-wearing/blob/v1.0.0-rc.1/export.py
- Detalle de benchmarks: https://github.com/wang1415926/yolo26-person-wearing/blob/v1.0.0-rc.1/benchmarks/person.csv
