# Tia-3575/leaf-classifier

## Resumen

`Tia-3575/leaf-classifier` es un clasificador de imágenes basado en MobileNetV2 (variante 1.0, entrada 224x224) afinado mediante transfer learning sobre el conjunto de datos `AI-Lab-Makerere/beans`. El modelo distingue tres clases de hojas de judía: `angular_leaf_spot`, `bean_rust` y `healthy`. Lo publica el usuario Tia-3575 como material docente para el programa MK:U "AI for Strategic Impact", y el propio autor advierte de que no debe emplearse para decisiones agrícolas reales.

Con 2.261.827 parámetros totales, es un modelo muy ligero orientado a inferencia en CPU o dispositivos de borde. Se distribuye en formatos ONNX y safetensors bajo licencia MIT, lo que facilita su uso en ejercicios de despliegue, pipelines de visión por computador y demostraciones educativas. Su relevancia es limitada fuera del ámbito formativo: no hay datos de benchmarks públicos ni validación en condiciones de campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (google/mobilenet_v2_1.0_224) con cabeza de clasificación de 3 clases |
| Parametros totales | 2.261.827 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en ONNX y safetensors |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/mobilenet_v2_1.0_224`, una red convolucional ligera con bloques residuales invertidos y convoluciones separables en profundidad, y se afina mediante transfer learning para clasificar hojas de judía en tres categorías. La model card indica una ejecución de entrenamiento denominada `baseline` con 3 épocas y una tasa de aprendizaje de 0.0003. No se detalla el tamaño del conjunto de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos, regularización o ajuste fino parcial de capas.

El conjunto de datos empleado es `AI-Lab-Makerere/beans`, que contiene fotografías de hojas de judía etiquetadas con las tres clases indicadas. No se especifica si se congeló el tronco convolucional, si se reentrenó por completo, ni qué función de pérdida o métrica se optimizó. El autor reporta una precisión de validación de 0.977, pero no se publican curvas de entrenamiento ni métricas por clase.

## Capacidades

- Clasificación de imágenes de hojas de judía en tres clases: `angular_leaf_spot`, `bean_rust` y `healthy`.
- Inferencia sobre imágenes RGB de 224x224 píxeles (resolución estándar de MobileNetV2 1.0).
- Ejecución ligera en CPU y dispositivos de borde gracias a su tamaño reducido (2,26 M de parámetros).
- Exportación a ONNX para integración en runtimes de inferencia (ONNX Runtime, etc.).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de procesamiento de audio o vídeo.

## Casos de uso

- Docencia y formación: el modelo sirve como ejemplo práctico de transfer learning y despliegue de clasificadores de imagen en el programa MK:U, permitiendo a estudiantes inspeccionar el pipeline completo desde el dataset hasta la inferencia.
- Prototipado de aplicaciones agrícolas educativas: puede integrarse en una demo web o móvil que muestre la clase detectada en una foto de hoja, siempre con fines ilustrativos y no para decisiones reales de cultivo.
- Pruebas de integración de ONNX en pipelines de visión: útil para validar que un flujo de preprocesado (redimensionado a 224x224, normalización) y postprocesado (softmax sobre 3 clases) funciona correctamente antes de sustituir el modelo por uno más robusto.
- Inferencia en dispositivos de borde: su reducido tamaño permite ejecutarlo en Raspberry Pi o microcontroladores con soporte ONNX para experimentos de clasificación en campo, con la advertencia de que la precisión fuera del dominio de entrenamiento no está garantizada.
- Benchmarking interno de herramientas de despliegue: comparar latencia y consumo entre ONNX Runtime, TensorFlow Lite u otros runtimes usando un modelo de referencia pequeño y bien delimitado.
- Generación de material didáctico sobre sesgos y limitaciones: el propio autor lo plantea como ejemplo de modelo con dominio estrecho (fotos bien iluminadas de un único dataset) para discutir por qué no debe desplegarse en producción sin validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una precisión de validación de 0.977 sobre el conjunto de validación del dataset `AI-Lab-Makerere/beans`, sin detallar métricas por clase, matriz de confusión ni comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (2,26 M de parámetros); cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en consumer GPU: sí, en todas; también en Raspberry Pi y dispositivos de borde con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime, TensorFlow Lite (previa conversión), ejecución directa con PyTorch o TensorFlow según el formato de pesos, y servidores de inferencia ligeros.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tia-3575/leaf-classifier | 2,26 M | No aplica (visión) | 0.977 acc. validación (dataset beans) | MIT | Hugging Face (ONNX, safetensors) |
| google/mobilenet_v2_1.0_224 | ~3,5 M | No aplica (visión) | ImageNet top-1 ~71,8 % | Apache 2.0 | Hugging Face / TF Hub |
| Modelos de clasificación de enfermedades de plantas (p. ej. PlantVillage) | Variable (millones) | No aplica (visión) | Depende del dataset y split | Variable | Repositorios académicos y Hugging Face |

La comparativa con modelos de clasificación de enfermedades de plantas en general no está disponible con datos verificables en la información proporcionada; el modelo base `google/mobilenet_v2_1.0_224` es la referencia directa más cercana.

## Limitaciones y advertencias

- El propio autor indica explícitamente que es un modelo docente y que no debe usarse para decisiones reales sobre cultivos.
- Entrenado solo con fotografías bien iluminadas de un único dataset (`AI-Lab-Makerere/beans`); no se ha probado con imágenes oscuras, borrosas, de otros cultivos ni de otras regiones.
- Riesgo de alucinación en el sentido de clasificaciones erróneas fuera de dominio: al ser un clasificador cerrado de 3 clases, siempre asignará una de ellas aunque la imagen no corresponda a una hoja de judía.
- Sin métricas por clase ni matriz de confusión publicadas, por lo que no se conoce el comportamiento ante clases desbalanceadas o casos límite.
- Licencia MIT: permite uso comercial y modificación, pero el autor desaconseja su uso en producción agrícola real.
- Sin soporte multilingüe ni de texto: es exclusivamente un clasificador de imagen.
- No se especifica el preprocesado exacto (normalización, recorte) esperado por el modelo, lo que puede afectar a la reproducibilidad de la precisión reportada.

## Enlaces

- Hugging Face: https://huggingface.co/Tia-3575/leaf-classifier
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
