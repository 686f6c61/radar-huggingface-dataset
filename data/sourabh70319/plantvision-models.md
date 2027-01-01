# sourabh70319/plantvision-models

## Resumen

PlantVision AI es un paquete de modelos ONNX para clasificación de imágenes orientado a la detección de enfermedades en plantas, con 38 clases procedentes del conjunto de datos PlantVillage. Lo publica el usuario sourabh70319 en Hugging Face bajo licencia MIT y está pensado para inferencia directa mediante runtime ONNX, sin necesidad de framework de deep learning.

El repositorio incluye dos exportaciones: un ResNet50 ajustado (fine-tuned) con entrada RGB de 224×224 y pesos en fp32, y un CNN personalizado de estilo VGG con entrada de 128×128 y compresión dinámica a int8 en las capas densas (las convolucionales permanecen en fp32). Todas las entradas siguen normalización ImageNet y el grafo expone un tensor de entrada llamado `input` y uno de salida llamado `logits`.

Es relevante en el nicho de visión agrícola porque ofrece un formato portable (ONNX) y ligero (0,2 GB de repositorio) que puede ejecutarse en CPU o dispositivos de borde, con una alternativa cuantizada int8 para despliegue de bajo coste. No obstante, el modelo tiene 0 descargas y 0 "likes", y la información técnica disponible (épocas, dataset exacto, métricas) es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (variante ajustada) y CNN personalizado de estilo VGG (dos exportaciones separadas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada 1×3×224×224 en ResNet50 y 1×3×128×128 en el Custom CNN) |
| Tipos de cuantizacion | fp32 (ResNet50); int8 dinámico en capas densas con convolucionales en fp32 (Custom CNN) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`resnet50.onnx`, `custom_cnn.fcint8.onnx`) |

## Arquitectura y entrenamiento

El repositorio contiene dos modelos distintos exportados a ONNX. El primero es un ResNet50 con ajuste fino (fine-tuning) sobre datos de PlantVillage, con entrada de imagen de 224×224 píxeles y normalización ImageNet, y pesos en fp32. El segundo es un CNN personalizado con topología de estilo VGG, entrada de 128×128 píxeles y cuantización dinámica int8 aplicada a las capas densas (las circunvolucionales se mantienen en fp32). Ambos grafos comparten interfaz: entrada llamada `input` y salida llamada `logits` sobre 38 clases.

No hay información proporcionada sobre el número de imágenes o épocas de entrenamiento, la composición exacta del dataset (más allá de la referencia a PlantVillage), si hubo aumentación de datos, regularización o ajuste de hiperparámetros, ni si se empleó algún esquema de destilación o graduación. Tampoco se detalla el ajuste de calibración durante la cuantización dinámica del Custom CNN.

## Capacidades

- Clasificación de imágenes de plantas en 38 clases (enfermedades y estados de plantas asociados a PlantVillage).
- Inferencia por lotes (batch) con entrada RGB estandarizada: 1×3×224×224 para ResNet50 y 1×3×128×128 para el Custom CNN.
- Normalización ImageNet incorporada en el contrato de entrada (el usuario debe aplicar la normalización correspondiente antes de la inferencia).
- Ejecución portable mediante runtime ONNX (ONNX Runtime, etc.) en CPU, GPU o dispositivos de borde.
- Variante cuantizada int8 en capas densas para reducir tamaño y coste computacional en despliegues con recursos limitados.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es un clasificador de imágenes puro.
- Multilingüismo: no aplica.

## Casos de uso

- **Diagnóstico móvil de campo para agricultores**: empaquetado en una aplicación móvil o de escritorio con ONNX Runtime, el modelo clasifica la hoja fotografiada y devuelve la clase de enfermedad; el Custom CNN int8 permite latencia y tamaño reducidos en smartphones de gama media.
- **Inspección automatizada en drones o robots agrícolas**: la variante ResNet50 con entrada 224×224 se integra en pipelines de visión embebida para escanear cultivos en campo y activar alertas tempranas cuando se detecta una clase patológica.
- **Procesamiento por lotes de imágenes en servidor**: el ResNet50 en fp32, ejecutado con ONNX Runtime sobre GPU o CPU multi-hilo, procesa archivos de inspección fitosanitaria para etiquetar grandes volúmenes antes de una revisión humana.
- **Sistema de triaje para centros de extensión agrícola**: el clasificador puede preetiquetar muestras recibidas de productores para priorizar las que requieren análisis experto, reduciendo el tiempo de respuesta de técnicos.
- **Despliegue en dispositivos de borde sin internet**: al no requerir framework de deep learning completo y poder ejecutarse con ONNX Runtime en CPU, el modelo funciona en dispositivos con conectividad limitada, como estaciones de campo con Raspberry Pi o similar.
- **Validación en entornos de investigación educativa**: por la licencia MIT y la simplicidad del formato ONNX, es utilizable en asignaturas o prototipos de visión aplicada para demostrar despliegue de clasificadores de enfermedades de plantas en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye exactitud, F1, matriz de confusión ni comparaciones con otras arquirecturas.

## Requisitos de hardware

- **ResNet50 fp32 (1×3×224×224)**: alrededor de 100–200 MB de pesos efectivos (la cifra exacta no está publicada); cabe holgadamente en GPU consumer como RTX 3060, RTX 4090 o incluso en CPU con varios núcleos. Se recomienda al menos 4 GB de VRAM para lotes grandes y RTX/A100 para servidores de producción.
- **Custom CNN int8 en capas densas (1×3×128×128)**: tamaño y consumo menores que la variante ResNet50; apropiado para CPU, Raspberry Pi y dispositivos de borde, además de GPUs consumer.
- **Opciones de despliegue**: ONNX Runtime (CPU/GPU), con conversiones adicionales a TensorRT, OpenVINO o DirectML si fuese necesario; puede servirse a través de servidores que ejecuten ONNX Runtime (por ejemplo, Triton Inference Server con backend de ONNX).
- **Latencia y throughput**: no disponibles en la información proporcionada; deben medirse en destino y con el proveedor de ejecución elegido (CPU frente a GPU) y el tamaño del batch.
- **Memoria de sistema**: el repositorio de 0,2 GB sugiere que ambos modelos caben con holgura en la memoria de dispositivos corrientes.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada sobre este modelo frente a alternativas de clasificación de enfermedades de plantas (tales como variantes de ResNet, EfficientNet o MobileNet entrenadas sobre PlantVillage). No obstante, la tabla siguiente refleja los atributos conocidos del modelo frente a categorías cercanas genéricas; las cifras de estas alternativas genéricas no provienen de la información proporcionada, por lo que se indica "no disponible" donde no corresponde afirmar nada.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantVision AI ResNet50 (este modelo) | no disponible | 224×224 | no disponible | MIT | Hugging Face (0 descargas, 0 likes) |
| PlantVision AI Custom CNN int8 (este modelo) | no disponible | 128×128 | no disponible | MIT | Hugging Face (0 descargas, 0 likes) |
| Alternativas de clasificación de enfermedades de plantas en PlantVillage | no disponible | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- El modelo se entrena presumiblemente sobre PlantVillage, un dataset con imágenes de laboratorio y fondos homogéneos; el rendimiento en campo real (iluminación variable, hojas superpuestas, fondos complejos) puede degradarse y no se han publicado validaciones al respecto.
- No se han reportado métricas de exactitud, F1 ni matrices de confusión, por lo que la fiabilidad real de la predicción no se puede verificar con la información disponible.
- Riesgo de sobreajuste a las 38 clases del dataset: cualquier cultivo o patología fuera de esas clases será forzado a una de las etiquetas existentes, con alta probabilidad de error.
- No existen sesgos documentados por región geográfica ni período vegetativo del cultivo; se recomienda evaluación local antes de uso en producción.
- La cuantización int8 dinámica del Custom CNN puede introducir pérdida de precisión ligera respecto a la versión fp32; no se publican comparaciones de precisión entre ambas variantes.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero no hay garantía de soporte, mantenimiento ni actualizaciones del autor.
- Repositorio con 0 descargas y 0 likes y creado/actualizado el mismo día: no existe comunidad ni evidencia pública de uso que respalde la calidad del modelo.
- El contrato de inferencia exige aplicar normalización ImageNet y los nombres exactos de tensores `input` y `logits`; una integración incorrecta (por ejemplo, sin normalización o con orden de canales BGR) producirá salidas erróneas sin aviso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sourabh70319/plantvision-models
- Paper de ResNet original: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
- Repositorio de código del modelo: no disponible en la información proporcionada
