# noma4i/photo-kind-classifier

## Resumen

photo-kind-classifier es un clasificador de imágenes de ocho clases desarrollado por el usuario noma4i (noma4i) y publicado en Hugging Face. Su función es determinar qué muestra una fotografía de un anuncio inmobiliario: una habitación interior, la fachada de un edificio, un plano, una vista aérea, una zona común del edificio, un espacio exterior privado, el entorno del barrio o un gráfico promocional. El modelo se emplea en una plataforma de datos inmobiliarios para enrutar cada foto al propietario correcto (la vivienda, el edificio o el barrio) y para decidir el orden de presentación de las imágenes.

Técnicamente se trata de una red YOLOv8s-cls afinada sobre fotos de propiedades y exportada a ONNX con pesos FP32. El autor lo describe como de grado de producción, con un despliegue a escala de cientos de millones de imágenes. El archivo ONNX ocupa 42,5 MB y acepta entradas RGB de 288 x 288 píxeles.

Es relevante para equipos que construyen pipelines de datos inmobiliarios porque ofrece una clasificación rápida (unos 36 ms por foto en un solo hilo de CPU) con un consumo de memoria contenido, lo que permite procesar grandes volúmenes de imágenes sin infraestructura GPU dedicada. La licencia Apache-2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s-cls (red de clasificación de imágenes de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 288 x 288) |
| Tipos de cuantizacion | FP32 (único formato publicado) |
| Idiomas soportados | inglés (etiquetas de clase en inglés; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`yolov8s_cls_v10.onnx`, 42.540.196 bytes) |

## Arquitectura y entrenamiento

El modelo es una YOLOv8s-cls, la variante de clasificación de la familia YOLOv8 de Ultralytics, afinada sobre fotografías de propiedades inmobiliarias y exportada a ONNX. La entrada es un tensor float32 de forma `[1, 3, 288, 288]` en orden de canales primero y espacio de color RGB; la salida es un tensor float32 `[1, 8]` con probabilidades de clase en un orden fijo. El preprocesado incluye conversión a sRGB, aplanado del canal alfa, repetición a tres bandas si la imagen es en gris, uso del primer fotograma en GIF animados, redimensionado del lado corto a 288 con interpolación bilineal, recorte central a 288 x 288 y normalización dividiendo por 255 con media 0 y desviación típica 1.

No se publican detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que el modelo es de clasificación y no generativo. El autor indica explícitamente que las imágenes de entrenamiento no se publican. La model card menciona que el modelo se usa en producción a escala de cientos de millones de imágenes, pero no aporta métricas de precisión ni curvas de validación.

## Capacidades

- Clasificación de imágenes en ocho clases fijas: `aerial`, `exterior`, `floor_plan`, `interior`, `local`, `promo`, `shared_amenities` y `private_outdoor`.
- Salida de probabilidades por clase (softmax sobre ocho logits), lo que permite umbralizar o combinar con reglas de negocio.
- Procesamiento de imágenes RGB con soporte para canal alfa (se aplana), imágenes en escala de grises (se replican a tres bandas) y GIF animados (se usa el primer fotograma).
- Inferencia en CPU y GPU mediante ONNX Runtime; el autor reporta unos 36 ms por foto en un hilo de CPU y unos 22 ms en una RTX 5080.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador de imágenes.
- Capacidad multilingüe no aplica; las etiquetas de clase están en inglés.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades más allá de la clasificación.

## Casos de uso

- Enrutado de fotos en plataformas inmobiliarias: cada imagen de un anuncio se clasifica para asignarla al propietario correcto (vivienda, edificio o barrio) según si es interior, exterior, zona común o entorno, lo que automatiza la organización de catálogos a gran escala.
- Ordenación de la galería de un anuncio: el modelo permite decidir qué fotos se muestran primero (por ejemplo, priorizar interiores y fachada sobre planos o imágenes promocionales) mejorando la experiencia del usuario en portales inmobiliarios.
- Filtrado de imágenes no útiles: la clase `promo` detecta tarjetas de agente, logotipos, avisos de "foto próximamente" y gráficos publicitarios, lo que permite descartarlos antes de publicar un anuncio.
- Moderación y limpieza de datasets: al clasificar lotes masivos de imágenes se pueden separar planos, vistas aéreas y fotos de barrio para entrenar otros modelos o para auditorías de calidad del catálogo.
- Procesamiento por lotes en CPU: gracias a sus 36 ms por foto en un solo hilo y 270 MB de RAM, se puede integrar en pipelines de ingestión sin GPU, procesando millones de imágenes en servidores convencionales.
- Detección de planos para extracción posterior: la clase `floor_plan` permite aislar planos de planta y enviarlos a un pipeline de OCR o de visión especializado, evitando que se mezclen con fotografías.
- Enriquecimiento de metadatos en tiempo real: al clasificar cada imagen en el momento de la subida se pueden generar etiquetas automáticas que alimenten motores de búsqueda o sistemas de recomendación inmobiliaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente aporta datos de velocidad y memoria, no de precisión:

| Metrica | Valor reportado |
|---|---|
| Velocidad en CPU (1 hilo) | ~36 ms por foto, ~28 fotos/s |
| Velocidad en GPU (RTX 5080) | ~22 ms por foto, ~46 fotos/s |
| Memoria en proceso CPU | ~270 MB de RAM |
| Memoria en proceso GPU | ~1,5 GB de RAM y ~560 MB de VRAM |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 560 MB en GPU según el autor (proceso completo con ~1,5 GB de RAM del sistema).
- GPU recomendadas: el autor cita una RTX 5080; cualquier GPU consumer con al menos 1 GB de VRAM libre debería ser suficiente, aunque no se detallan otras pruebas.
- Cabe en GPU consumer: sí, con un consumo de VRAM muy bajo (~560 MB).
- Opciones de despliegue: ONNX Runtime (CPU y GPU), con ejemplos en la model card usando `CPUExecutionProvider`; al ser un archivo ONNX estándar puede servirse con cualquier runtime compatible con ONNX.
- Latencia y throughput: ~36 ms/foto y ~28 fotos/s en CPU de un hilo; ~22 ms/foto y ~46 fotos/s en RTX 5080. El autor advierte que estas cifras incluyen decodificación, redimensionado, tensor y ejecución del modelo, y que Pillow y libvips pueden producir diferencias en la tercera cifra decimal de las probabilidades por usar filtros de redimensionado ligeramente distintos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la información proporcionada. Como referencia cualitativa, se puede comparar con otros clasificadores de imágenes genéricos, pero no hay métricas de precisión que permitan una comparación rigurosa:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| noma4i/photo-kind-classifier | no disponible | 288 x 288 RGB | Apache-2.0 | ONNX en Hugging Face |
| YOLOv8s-cls (base Ultralytics) | no disponible | 224 x 224 (por defecto) | AGPL-3.0 (Ultralytics) | Diversos formatos |
| CLIP ViT-B/32 (clasificación zero-shot) | ~151 M | 224 x 224 | MIT (OpenAI) | Diversos formatos |

La comparación con CLIP es pertinente porque este último permite clasificación zero-shot con etiquetas arbitrarias, mientras que photo-kind-classifier está especializado en ocho clases inmobiliarias y no requiere prompts. No obstante, no hay datos de precisión comparativos en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para fotos inmobiliarias; fuera de ese dominio su precisión no está garantizada y no se documenta.
- Las imágenes de entrenamiento no se publican, por lo que no es posible auditar la composición del dataset ni detectar sesgos demográficos o geográficos.
- No se reportan métricas de precisión, recall, F1 ni matrices de confusión; el autor indica que los ejemplos mostrados son ilustrativos y no miden accuracy.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes ambiguas (por ejemplo, una terraza comunitaria frente a una privada).
- El modelo solo maneja etiquetas en inglés y no procesa texto; no es multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es Ultralytics/YOLOv8, cuya licencia original es AGPL-3.0; conviene verificar las implicaciones de la cadena de licencias antes de un despliegue comercial.
- El único formato publicado es ONNX FP32; no hay versiones cuantizadas (INT8, FP16) ni GGUF, lo que limita optimizaciones de despliegue.
- El preprocesado debe replicarse con precisión (resize bilineal, recorte central, normalización) para obtener resultados consistentes; diferencias en la librería de redimensionado pueden alterar las probabilidades en la tercera cifra decimal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noma4i/photo-kind-classifier
- Archivo ONNX: https://huggingface.co/noma4i/photo-kind-classifier/blob/main/yolov8s_cls_v10.onnx
- Ejemplos de predicciones: https://huggingface.co/noma4i/photo-kind-classifier/tree/main/examples
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Documentación de ONNX Runtime: https://onnxruntime.ai/
