# phanlipo/pokemon-classifier-onnx

## Resumen

`phanlipo/pokemon-classifier-onnx` es la exportación a ONNX Runtime del modelo `imjeffhi/pokemon_classifier`, un clasificador de imágenes basado en Vision Transformer (ViT) entrenado para identificar 898 clases distintas de Pokémon. Lo publica el usuario phanlipo y su función es facilitar el despliegue del clasificador original en entornos de inferencia ligeros que consumen grafos ONNX, sin necesidad de depender de PyTorch en producción.

El modelo no añade entrenamiento nuevo: se trata de una conversión directa del checkpoint original, con dos variantes disponibles en el repositorio, una en FP32 (`model.onnx`) y otra con cuantización dinámica INT8 (`model_quantized.onnx`), ambas en opset 17. El tamaño del repositorio es de 0,4 GB y se distribuye bajo licencia MIT.

Su relevancia radica en que permite ejecutar un clasificador ViT de 898 clases en runtimes de inferencia multiplataforma (ONNX Runtime, CPU o GPU) con unas latencias y requisitos de memoria reducidos, lo que lo hace útil en aplicaciones de demostración, prototipos o pipelines donde no se dispone de un stack de deep learning completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), exportado a ONNX (opset 17) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision por imagen; entrada fija de 224 × 224 RGB) |
| Tipos de cuantizacion | FP32 (`model.onnx`) e INT8 dinamica para capas lineales elegibles (`model_quantized.onnx`) |
| Idiomas soportados | no disponible (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) |
| Clases de salida | 898 (logits de forma `[1, 898]`) |
| Preprocesado | Redimensionar a 224 × 224 bilineal, normalizar `pixel / 127.5 - 1`, entrada `float32 [1,3,224,224]` en orden RGB |
| Modelo base | `imjeffhi/pokemon_classifier` |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Vision Transformer (ViT), el modelo base `imjeffhi/pokemon_classifier`. El autor de la exportación no ha publicado detalles adicionales sobre la arquitectura interna, como número de capas, dimensión de embeddings, número de cabezas de atención ni número de parámetros totales. Tampoco se detalla la composición del dataset de entrenamiento ni el número de tokens o imágenes utilizadas, ni se menciona el uso de técnicas de alineación como RLHF o DPO, algo esperable dado que se trata de un clasificador supervisado de imágenes.

La aportación de esta ficha es exclusivamente la conversión a ONNX mediante el formato de operadores opset 17. El autor indica explícitamente que no se ha realizado entrenamiento adicional: el modelo es una exportación del checkpoint original disponible en el repositorio de `imjeffhi/pokemon_classifier`. Se ofrecen dos variantes, una en precisión FP32 y otra con cuantización dinámica INT8 aplicada a las capas lineales elegibles, lo que reduce el tamaño del grafo y los requisitos de cómputo a costa de posibles variaciones en el orden de las predicciones, como advierte el propio autor.

## Capacidades

- Clasificación de imágenes en 898 categorías de Pokémon a partir de una imagen RGB de 224 × 224 píxeles.
- Inferencia en ONNX Runtime sobre CPU y GPU sin requerir PyTorch.
- Salida en forma de logits (`[1, 898]`); el autor recomienda aplicar `argmax` y consultar `id2label` en `config.json` para obtener el nombre de la clase, y `softmax` para obtener puntuaciones relativas.
- Ejecución de una única imagen por llamada dado el shape fijo `[1,3,224,224]`.
- No dispone de generación de texto, razonamiento, código ni capacidades multimodales más allá de la clasificación de imágenes.
- No dispone de soporte de tool calling, function calling ni uso como agente.
- No dispone de capacidades multilingües: el modelo no procesa lenguaje natural.

## Casos de uso

- **Aplicación web o móvil de reconocimiento de Pokémon**: el modelo puede integrarse en una interfaz ligera que recibe una imagen del usuario, la redimensiona a 224 × 224 y consulta la etiqueta predicha mediante `id2label`. Al ejecutarse en ONNX Runtime, es viable en el navegador con ONNX Runtime Web o en un dispositivo con un backend de inferencia mínimo.
- **Pipeline de clasificación por lotes en servidor**: el autor del modelo base, `imjeffhi/pokemon_classifier`, puede utilizarse para clasificar repositorios de fan art o capturas de juego; la versión ONNX simplifica el despliegue en contenedores sin dependencias de PyTorch.
- **Prototipos y demos para educación**: sirve como ejemplo didáctico de pipeline completo de visión (preprocesado, inferencia y postprocesado con `argmax` y `softmax`) usando únicamente una librería de inferencia.
- **Sistema de etiquetado asistido en datasets temáticos**: el modelo permite preetiquetar imágenes de personajes para su revisión manual posterior, aunque su salida es una única clase por imagen y no detecta múltiples Pokémon en una misma imagen.
- **Aplicaciones de juego o modding**: puede usarse en herramientas de escritorio que clasifiquen iconos o sprites extraídos de ROMs y datasets de fans, aprovechando la variante INT8 para reducir el consumo de memoria.
- **Benchmark interno de clasificación de imágenes fine-grained**: con 898 clases, un tamaño reducido de entrada y un runtime estandarizado, encaja como caso de prueba de pipelines ONNX Runtime y comparativas de cuantización.

Hay que tener en cuenta que el modelo siempre devuelve la clase más probable entre las 898 conocidas, incluso para imágenes no relacionadas. Los casos de uso deben incluir un umbral de confianza sobre la probabilidad resultante de `softmax` para descartar entradas fuera de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. La variante FP32 ocupa del orden de cientos de megabytes (el repositorio completo mide 0,4 GB, incluyendo ambas variantes y ficheros de configuración), por lo que cabe holgadamente en GPUs de consumo. La variante INT8 reduce aún más el tamaño de los pesos.
- **GPU recomendadas**: cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML) es válida; modelos como RTX 4090 o superiores sobran para esta carga. En CPU también es viable.
- **Consumer GPU**: sí, el modelo cabe en cualquier GPU consumer y puede ejecutarse en CPU.
- **Opciones de despliegue**: ONNX Runtime (Python, C++, C#, Web) y cualquier runtime compatible con ONNX (TensorRT con conversión previa, OpenVINO, entre otros).
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `phanlipo/pokemon-classifier-onnx` | ViT (exportación ONNX) | 898 | ONNX (FP32 e INT8 dinámica) | MIT | Hugging Face |
| `imjeffhi/pokemon_classifier` | ViT | 898 (configuración `id2label` compartida) | Checkpoint original (no ONNX) | no disponible | Hugging Face |
| Otros clasificadores de Pokémon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada otros clasificadores comparables que permitan una tabla con parámetros y benchmarks verificables.

## Limitaciones y advertencias

- **Siempre devuelve una clase**: incluso ante imágenes que no sean Pokémon, el modelo asigna una de las 898 clases. Es imprescindible aplicar un umbral sobre la probabilidad de `softmax` o un mecanismo de rechazo en producción.
- **La cuantización puede alterar el orden de las predicciones**: el autor advierte de que la variante INT8 puede modificar los rankings entre clases respecto a la versión FP32.
- **Dependencias del preprocesado**: es obligatorio redimensionar a 224 × 224 con interpolación bilineal, normalizar `pixel / 127.5 - 1` y usar el orden de canales RGB; cualquier desviación degrada las predicciones.
- **Sin soporte de detección**: el modelo clasifica una única imagen como una única clase; no detecta múltiples Pokémon simultáneamente ni genera bounding boxes.
- **Licencia**: el autor indica que la exportación no otorga derechos adicionales y recomienda consultar los permisos del modelo base antes de redistribuir. La licencia declarada en esta ficha es MIT, pero los derechos subyacentes dependen del modelo original.
- **Idiomas y texto**: al ser un modelo puro de imagen, no dispone de capacidades de procesamiento de lenguaje ni de multilingüismo.
- **Sesgos**: el autor no publica información sobre sesgos del dataset de entrenamiento ni sobre el equilibrio de las 898 clases.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/phanlipo/pokemon-classifier-onnx
- Modelo base: https://huggingface.co/imjeffhi/pokemon_classifier
- Versión concreta del modelo base referenciada: https://huggingface.co/imjeffhi/pokemon_classifier/tree/a0320ae82f402f7caba6e988efd1d5e6d10f99cf
