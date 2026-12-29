# nina357/flower-classification-model

## Resumen
El modelo `nina357/flower-classification-model` es un clasificador de imágenes de flores desarrollado por nina357 como ejercicio de un curso universitario de MLOps. Recibe una fotografía en formato RGB de 180 x 180 píxeles y la clasifica en una de cinco categorías: margarita (daisy), diente de león (dandelion), rosa, girasol o tulipán. La arquitectura parte de MobileNetV2 preentrenada en ImageNet y se ha ajustado mediante transfer learning con un pequeño cabezal de capas densas.

Es relevante como ejemplo compacto y reproducible de transfer learning aplicado a un problema de visión por computador con recursos limitados: el modelo ocupa unos 35 MB y alcanza un 91,1 % de exactitud sobre el conjunto de prueba (4.416 imágenes). Su utilidad práctica está acotada a la clasificación de las cinco categorías indicadas; no es un clasificador genérico de flores.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (preentrenada en ImageNet) con capas de ajuste: Dense(512, ReLU), Dropout(0.3), Dense(5, softmax) |
| Parametros totales | no disponible (el tamaño del fichero de pesos es de unos 35 MB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes, entrada de 180 x 180 x 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetado del repositorio; la entrada es una imagen) |
| Licencia | MIT |
| Formato de pesos | Keras (`flower_model.keras`); no se distribuyen GGUF ni safetensors |

## Arquitectura y entrenamiento
El modelo reutiliza MobileNetV2 preentrenada en ImageNet como base y le añade un cabezal personalizado: una capa densa de 512 unidades con activación ReLU, un dropout del 0,3 y una capa de salida de 5 unidades con softmax. La entrada es una imagen RGB de 180 x 180 píxeles con valores de píxel en el rango 0-255; la primera capa normaliza automáticamente esos valores al rango -1 a 1. El conjunto de datos empleado es `flower_photos` de TensorFlow, con 3.670 fotografías procedentes de Flickr bajo licencia CC BY 2.0, divididas en un 80 % de entrenamiento y un 20 % de prueba antes de generar las copias aumentadas (5 copias por foto con rotación y recorte aleatorios) para evitar fuga de información entre particiones. El ajuste se realizó con el optimizador Adam, tasa de aprendizaje 0,0001, tamaño de lote de 32 y 3 épocas.

## Capacidades
- Clasificación de imágenes en 5 clases: margarita, diente de león, rosa, girasol y tulipán.
- Salida de probabilidades softmax sobre las 5 clases (suman 1).
- Inferencia mediante la librería Keras/TensorFlow; el repositorio incluye un ejemplo de uso con `hf_hub_download`, `tf.keras.models.load_model` y `tf.keras.utils.load_img`.
- Normalización interna de píxeles; conviene convertir a RGB si la imagen se carga con OpenCV, que trabaja en BGR.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, modalidad de texto ni audio.

## Casos de uso
- Clasificación automática en aplicaciones de jardinería o identificación de flora doméstica: el modelo procesa una foto y devuelve la categoría entre las cinco clases aprendidas; por su tamaño (35 MB) puede ejecutarse embebido en un móvil o en un servicio ligero.
- Etiquetado masivo de álbumes de fotos de flores: se puede pasar un lote de imágenes de 180 x 180 píxeles por el modelo para asignar etiquetas entre las cinco categorías, reduciendo el trabajo manual de etiquetado.
- Prototipo educativo de MLOps: el repositorio incluye scripts, `config.json`, `classification_report.json` y gráficas de entrenamiento, lo que lo convierte en un ejemplo didáctico reproducible de transfer learning y despliegue con Keras.
- Filtro previo en un pipeline de clasificación más amplio: ante una imagen que se sabe que contiene una de las cinco flores, el modelo puede descartar las clases improbables antes de pasar por un clasificador más costoso.
- Control vegetal en aplicaciones de tienda o floristería: la clasificación entre las cinco categorías permite organizar automáticamente catálogos de productos cuando solo se manejan esas especies.
- Monitorización de colecciones botánicas en jardines temáticos: el modelo sirve para etiquetar automáticamente las capturas de las cinco especies y generar registros de presencia.

## Benchmarks y rendimiento
El autor únicamente publica resultados de evaluación sobre su propio conjunto de prueba; no hay comparativas con otros modelos en la información disponible.

| Metrica | Valor |
|---|---|
| Exactitud en test (4.416 imágenes = 736 originales x 6) | 91,1 % |
| Exactitud en las 736 imágenes originales | 92,1 % |

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| daisy | 0,98 | 0,88 | 0,92 |
| dandelion | 0,93 | 0,97 | 0,95 |
| roses | 0,90 | 0,84 | 0,87 |
| sunflowers | 0,86 | 0,98 | 0,92 |
| tulips | 0,90 | 0,86 | 0,88 |

Advertencia del autor: el mismo conjunto de prueba se empleó para seleccionar el modelo, por lo que la exactitud sobre fotos completamente nuevas será probablemente inferior.

## Requisitos de hardware
- No requiere GPU para inferencia: con unos 35 MB de pesos, el modelo cabe en CPU y en dispositivos con poca memoria.
- GPU recomendadas: cualquier GPU moderna sirve para el ajuste; la inferencia es viable incluso en CPU. No hay datos concretos de VRAM en la información proporcionada.
- Cabe en GPU de consumo, móviles y dispositivos embebidos.
- Opciones de despliegue: TensorFlow/Keras nativo y, potencialmente, TensorFlow Lite o TensorFlow Serving; la model card no documenta integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y rendimiento: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nina357/flower-classification-model` | ~35 MB de pesos (no desglosados) | 180 x 180 RGB | 91,1 % en test (5 clases) | MIT | Hugging Face |
| MobileNetV2 (classifier original de ImageNet) | ~14 M | 224 x 224 RGB | ~71 % top-1 en ImageNet | Apache 2.0 | TensorFlow / Keras |
| Otros clasificadores de flores basados en MobileNetV2/ViT | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otros clasificadores de flores específicos comparables en la información proporcionada.

## Limitaciones y advertencias
- Solo reconoce 5 clases; cualquier imagen que no pertenezca a una de ellas se asigna igualmente a una de las cinco categorías, sin salida de "desconocido".
- Las rosas son la clase más difícil: aproximadamente un 16 % de las imágenes de rosa se clasifican incorrectamente.
- La exactitud reportada puede estar sobreestimada porque el mismo conjunto de prueba se utilizó para la selección del modelo.
- Las copias aumentadas proceden de las imágenes originales; la métrica sobre fotos completamente nuevas es probablemente menor.
- El modelo no maneja texto ni capacidades conversacionales; no dispone de mecanismos de generación.
- La licencia MIT permite uso comercial, pero el conjunto de datos de entrenamiento tiene licencia CC BY 2.0 y requiere atribución a los fotógrafos según `LICENSE.txt` en la descarga original.
- El idioma declarado es inglés, aunque la entrada es una imagen y no hay procesamiento de texto.
- No se documentan procesos de calibración de probabilidades; las salidas softmax no deben interpretarse como confianza calibrada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nina357/flower-classification-model
- Repositorio de código en GitHub: https://github.com/nina-taghavi/data6_MLOpsPortfolioExercise
- Dataset `flower_photos` de TensorFlow: https://storage.googleapis.com/download.tensorflow.org/example_images/flower_photos.tgz
- Licencia CC BY 2.0: https://creativecommons.org/licenses/by/2.0/
