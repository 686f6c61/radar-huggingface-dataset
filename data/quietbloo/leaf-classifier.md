# quietbloo/leaf-classifier

## Resumen

`quietbloo/leaf-classifier` es un modelo de clasificación de imágenes basado en MobileNetV2, desarrollado por el usuario quietbloo como material docente para el programa MK:U *AI for Strategic Impact*. Su tarea es clasificar fotografías de hojas de judía en tres categorías: `angular_leaf_spot`, `bean_rust` y `healthy`, distinguiendo entre dos enfermedades foliares comunes y tejido sano.

El modelo se ha obtenido mediante transfer learning sobre `google/mobilenet_v2_1.0_224`, con un ajuste fino de 3 épocas a una tasa de aprendizaje de 0,0003 sobre el dataset `AI-Lab-Makerere/beans`. Su tamaño reducido (2,26 millones de parámetros) y su formato safetensors lo hacen ligero y fácil de desplegar en entornos de enseñanza o prototipado.

Es relevante como ejemplo reproducible de transfer learning aplicado a agricultura, no como herramienta de producción: el propio autor advierte explícitamente de que no debe usarse para decisiones reales sobre cultivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (base `google/mobilenet_v2_1.0_224`, fine-tuning) |
| Parametros totales | 2.261.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-classification |
| Clases | angular_leaf_spot, bean_rust, healthy |
| Dataset de entrenamiento | AI-Lab-Makerere/beans |
| Precisión en validación | 0,977 |

## Arquitectura y entrenamiento

El modelo emplea una red convolucional MobileNetV2 con factor de anchura 1,0 y resolución de entrada 224×224 píxeles, la variante estándar de `google/mobilenet_v2_1.0_224`. Sobre esa base preentrenada se aplicó transfer learning para adaptar la cabeza de clasificación a las tres clases del dataset de hojas de judía.

El entrenamiento consistió en una ejecución denominada `baseline`, de 3 épocas con tasa de aprendizaje 0,0003. No se documentan en la información disponible detalles sobre aumentos de datos, optimizador, tamaño de lote, número de tokens (no aplica) ni técnicas de regularización adicionales. Tampoco se indica si se congelaron capas de la base durante el ajuste.

## Capacidades

- Clasificación de imágenes de hojas de judía en tres categorías: `angular_leaf_spot`, `bean_rust` y `healthy`.
- Precisión de validación reportada de 0,977 sobre el dataset de entrenamiento.
- Inferencia ligera gracias a la arquitectura MobileNetV2 y a los 2,26 millones de parámetros.
- Compatible con el pipeline `image-classification` de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión general más allá de la clasificación entrenada.
- No dispone de modo de razonamiento, audio ni otras modalidades.

## Casos de uso

- Docencia y aprendizaje práctico de transfer learning: el modelo sirve como ejemplo completo y reproducible para enseñar a ajustar una CNN preentrenada con un dataset pequeño, tal y como indica su autor en el contexto del programa MK:U.
- Prototipado de clasificadores agrícolas: permite validar rápidamente un pipeline de clasificación de enfermedades foliares antes de invertir en datasets mayores o modelos más grandes.
- Demostraciones en notebooks y talleres: su tamaño reducido (2,26 M de parámetros) y formato safetensors facilitan cargarlo en entornos con recursos limitados, como portátiles o aulas.
- Evaluación de pipelines de visión en Hugging Face: sirve para probar el pipeline `image-classification` con un modelo real y comprobar el flujo de carga, preprocesado e inferencia.
- Base para experimentos de comparación de arquitecturas: puede usarse como línea base frente a otras CNN ligeras (EfficientNet, MobileNetV3) en el mismo dataset de hojas.
- Ejercicio de análisis de limitaciones: el propio modelo documenta sus restricciones (iluminación, región, cultivo), lo que lo convierte en un caso útil para enseñar a evaluar riesgos y sesgos en modelos de visión.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Precisión en validación | 0,977 | Dataset AI-Lab-Makerere/beans, ejecución `baseline` |

No se han publicado resultados de benchmarks adicionales (por ejemplo, matrices de confusión, F1 por clase o evaluación en conjuntos externos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de megabytes, dado que el modelo tiene 2,26 millones de parámetros en safetensors (peso aproximado de unos pocos MB en float32).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencias de milisegundos por imagen.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o superior, y también en GPUs integradas.
- Opciones de despliegue: pipeline `image-classification` de Hugging Face Transformers, TorchServe, ONNX Runtime o exportación a TFLite para dispositivos móviles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quietbloo/leaf-classifier | 2,26 M | Clasificación de hojas de judía (3 clases) | No aplica | MIT | Hugging Face |
| google/mobilenet_v2_1.0_224 | ~3,5 M (cabeza ImageNet) | Clasificación de imágenes general (ImageNet, 1000 clases) | No aplica | Apache 2.0 | Hugging Face / TF Hub |
| EfficientNet-B0 | ~5,3 M | Clasificación de imágenes general (ImageNet) | No aplica | Apache 2.0 | Hugging Face / TF Hub |

No se dispone de datos de benchmarks comparativos entre estos modelos en el dataset de hojas de judía en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que es un modelo docente y que no debe usarse para decisiones reales sobre cultivos.
- Entrenado únicamente con fotografías bien iluminadas de un solo dataset (`AI-Lab-Makerere/beans`); no se ha probado con imágenes oscuras, borrosas, de otros cultivos ni de otras regiones.
- Riesgo de alucinación en el sentido de falsos positivos o negativos: al ser un clasificador de 3 clases, siempre asignará una de ellas aunque la imagen no corresponda a una hoja de judía.
- Sesgos potenciales derivados de la composición del dataset de entrenamiento (condiciones de captura, variedades y regiones no representadas).
- Licencia MIT: permite uso comercial, pero las limitaciones técnicas y la advertencia del autor desaconsejan su uso en producción agrícola real.
- No se documentan métricas por clase, matriz de confusión ni evaluación en conjuntos externos, por lo que la precisión de 0,977 debe interpretarse solo en el contexto del conjunto de validación del dataset.
- No dispone de componente de texto ni multilingüe; cualquier aplicación con texto requeriría un modelo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quietbloo/leaf-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
- Paper de MobileNetV2: https://arxiv.org/abs/1801.04381
