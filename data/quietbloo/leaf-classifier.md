# quietbloo/leaf-classifier

## Resumen

`quietbloo/leaf-classifier` es un clasificador de imágenes basado en MobileNetV2, desarrollado por el usuario quietbloo como material docente para el programa *AI for Strategic Impact* de MK:U. El modelo se ha obtenido mediante transfer learning a partir de `google/mobilenet_v2_1.0_224` y está especializado en la clasificación de hojas de judía en tres clases: mancha angular de la hoja (*angular_leaf_spot*), roya de la judía (*bean_rust*) y hoja sana (*healthy*).

Con 2.261.827 parámetros, es un modelo extremadamente ligero pensado para ejecutarse en CPU o en hardware de baja capacidad, y se distribuye en formatos ONNX y safetensors bajo licencia MIT. Su relevancia es fundamentalmente educativa: sirve como ejemplo reproducible de un pipeline completo de clasificación de imágenes con transfer learning, no como herramienta para decisiones agronómicas reales.

El autor declara una precisión de validación de 0,947 tras un entrenamiento de 3 épocas con tasa de aprendizaje 0,0003 sobre el conjunto de datos `AI-Lab-Makerere/beans`. El modelo no está diseñado ni validado para uso en producción agrícola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (base `google/mobilenet_v2_1.0_224`, transfer learning) |
| Parametros totales | 2.261.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors) |
| Idiomas soportados | no disponible (clasificación de imágenes; etiquetas en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |
| Tarea | Clasificación de imágenes (image-classification) |
| Clases | `angular_leaf_spot`, `bean_rust`, `healthy` |
| Conjunto de datos | `AI-Lab-Makerere/beans` |
| Precisión de validación | 0,947 |
| Descargas en el Hub | 50 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV2, una red convolucional ligera con bloques residuales invertidos y convoluciones separables en profundidad, diseñada originalmente para inferencia en dispositivos con recursos limitados. El autor parte de los pesos preentrenados de `google/mobilenet_v2_1.0_224` (entrada de 224×224 píxeles) y aplica transfer learning para adaptar la cabeza de clasificación a las tres clases del conjunto `AI-Lab-Makerere/beans`.

El entrenamiento documentado corresponde a una ejecución denominada `baseline`, de 3 épocas con tasa de aprendizaje 0,0003, alcanzando una precisión de validación de 0,947. No se especifican en la información disponible el tamaño del lote, el optimizador, la estrategia de aumento de datos ni si se congelaron capas del backbone durante el ajuste fino. Tampoco se indica el número de imágenes de entrenamiento, validación o test, ni si se aplicó alguna técnica de regularización o calibración adicional.

## Capacidades

- Clasificación de imágenes de hojas de judía en tres categorías: mancha angular, roya y hoja sana.
- Inferencia ligera apta para CPU y dispositivos de borde, gracias a los 2,26 millones de parámetros de MobileNetV2.
- Exportación en ONNX para integración en runtimes de inferencia (ONNX Runtime, TensorRT, etc.) y en safetensors para uso con librerías de Python.
- Entrada de imagen de 224×224 píxeles, coherente con el preprocesamiento estándar de MobileNetV2.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Docencia y formación en visión por computador: el modelo sirve como ejemplo completo y reproducible de transfer learning sobre un dataset público, adecuado para que estudiantes de programas como *AI for Strategic Impact* practiquen el ciclo de carga de datos, ajuste fino, evaluación y exportación.
- Prototipado de aplicaciones agrícolas en el aula: permite construir una demo de clasificación de enfermedades foliares en judía con una webcam o un conjunto de imágenes de prueba, sin necesidad de GPU.
- Integración en pipelines de inferencia en el borde: al exportarse a ONNX y contar con 2,26 millones de parámetros, puede desplegarse en dispositivos como Raspberry Pi o microcontroladores con aceleración, siempre que se use como ejercicio y no para decisiones reales de cultivo.
- Evaluación comparativa de arquitecturas ligeras: sirve como línea base para comparar MobileNetV2 frente a otros backbones (EfficientNet, ResNet) en tareas de clasificación de hojas con el mismo dataset.
- Ejercicios de análisis de errores y sesgos: la precisión de 0,947 y las limitaciones declaradas (fotos bien iluminadas, un único dataset) permiten discutir en clase la brecha entre métricas de validación y robustez en condiciones reales.
- Referencia para auditoría de modelos docentes: al estar bajo licencia MIT y con pesos abiertos, puede inspeccionarse el pipeline completo para enseñar buenas prácticas de documentación de modelos (model card, limitaciones, licencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento proporcionado es la precisión de validación de 0,947 declarada por el autor en la model card, obtenida tras 3 épocas de entrenamiento con tasa de aprendizaje 0,0003. No se han publicado métricas por clase, matriz de confusión, F1, ni resultados sobre conjuntos de test independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,26 millones de parámetros en precisión FP32 el modelo ocupa aproximadamente 9 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo está pensado para ejecutarse incluso sin GPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (por ejemplo, GTX 1050, RTX 3060, RTX 4090) y también en CPU.
- Opciones de despliegue: ONNX Runtime (formato ONNX incluido), librerías de Python con safetensors, y frameworks estándar de visión como PyTorch o TensorFlow/Keras si se reconstruye la arquitectura MobileNetV2.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño del modelo, se espera una latencia de milisegundos por imagen en CPU moderna, pero no se ha publicado una medición concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `quietbloo/leaf-classifier` | 2.261.827 | Clasificación de hojas de judía (3 clases) | Imagen 224×224 | MIT | Hugging Face Hub (ONNX, safetensors) |
| `google/mobilenet_v2_1.0_224` | ~3,5 M (backbone completo con cabeza ImageNet) | Clasificación ImageNet (1000 clases) | Imagen 224×224 | Apache 2.0 (según model card original) | Hugging Face Hub / TensorFlow Hub |
| `AI-Lab-Makerere/beans` (dataset) | no aplica | Conjunto de datos de hojas de judía | Imágenes | no disponible | Hugging Face Datasets |

No se han identificado en la información proporcionada otros clasificadores específicos de hojas de judía comparables. La comparación con `google/mobilenet_v2_1.0_224` es la más directa, ya que es el backbone del que deriva este modelo; la diferencia principal es el dominio (ImageNet frente a tres clases agrícolas) y el número de parámetros de la cabeza de clasificación.

## Limitaciones y advertencias

- El propio autor indica que es un modelo docente y que no debe usarse para decisiones reales sobre cultivos.
- Entrenado únicamente con fotos bien iluminadas de un solo dataset (`AI-Lab-Makerere/beans`); no se ha probado con fotos oscuras, borrosas, de otros cultivos ni de otras regiones.
- Riesgo de alucinación o clasificación errónea fuera de distribución: cualquier imagen que no se parezca a las condiciones de entrenamiento puede recibir una etiqueta incorrecta con alta confianza.
- No se han publicado métricas por clase ni matriz de confusión, por lo que se desconoce si existe desequilibrio entre las tres clases.
- El entrenamiento es muy corto (3 épocas) y con una única ejecución `baseline`, sin validación cruzada ni conjunto de test independiente documentado.
- Licencia MIT: permite uso comercial y modificación, pero al ser un modelo docente sin garantías, su uso en producción agrícola no está respaldado por evidencia.
- No dispone de documentación sobre sesgos demográficos o geográficos más allá de la advertencia de "otras regiones".
- El repositorio tiene 50 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quietbloo/leaf-classifier
- Conjunto de datos: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
