# Nishma24/waste-classification-model

## Resumen

`Nishma24/waste-classification-model` es un modelo de clasificación binaria de imágenes de residuos desarrollado por el usuario Nishma24 y publicado en Hugging Face bajo licencia MIT. Se trata de una red neuronal convolucional (CNN) implementada con TensorFlow/Keras y distribuida en formato H5, cuyo propósito es distinguir entre dos categorías de residuos a partir de una fotografía.

El modelo resuelve un problema concreto de visión por computador aplicado a la gestión de residuos: la separación automática de desechos en dos clases. Su relevancia es limitada en el ecosistema actual, ya que se trata de un artefacto pequeño (0,1 GB de repositorio), sin pipeline declarado, sin idiomas especificados y sin métricas de evaluación publicadas en la información disponible.

No se dispone de datos sobre arquitectura interna, número de parámetros, resolución de entrada ni composición del dataset de entrenamiento. La ficha se elabora, por tanto, con la información disponible y marcando explícitamente los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional), framework TensorFlow / Keras |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en H5, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | H5 (Keras) |
| Tarea | Clasificación binaria de imágenes |
| Resolucion de entrada | no disponible |
| Numero de clases | 2 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de una CNN entrenada con TensorFlow/Keras para clasificación binaria de imágenes de residuos. No se especifica el número de capas, el tipo de bloques convolucionales, la existencia de conexiones residuales, ni si se partió de un backbone preentrenado (por ejemplo, ResNet, MobileNet o EfficientNet) o de un diseño propio desde cero.

Tampoco se documentan el número de imágenes de entrenamiento, la composición del dataset, las clases exactas (por ejemplo, orgánico frente a inorgánico, o reciclable frente a no reciclable), las técnicas de aumento de datos, la función de pérdida, el optimizador, el número de épocas ni si se aplicó validación cruzada. No hay mención a técnicas de regularización como dropout, batch normalization o weight decay. Toda esta información se considera no disponible.

## Capacidades

- Clasificación binaria de imágenes: asigna una de dos categorías a una imagen de residuos.
- Inferencia en CPU o GPU mediante TensorFlow/Keras, dado el formato H5.
- Carga directa con `tf.keras.models.load_model("waste_class.h5")`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe (el modelo no procesa texto).
- No se documenta modo de razonamiento explícito ni capacidades de audio o vídeo.
- No se documenta detección de objetos ni segmentación: la tarea es clasificación de imagen completa.

## Casos de uso

- Clasificación automática en plantas de reciclaje: el modelo puede integrarse en una línea de cinta transportadora con una cámara que capture imágenes de cada residuo y devuelva la categoría binaria para accionar un mecanismo de separación.
- Prototipado de aplicaciones móviles de reciclaje: al ser un H5 pequeño (0,1 GB de repositorio), puede convertirse a TensorFlow Lite y embeberse en una app móvil que indique al usuario en qué contenedor depositar un residuo.
- Educación ambiental: uso en talleres o demos interactivas donde se fotografía un objeto y el modelo indica su categoría, siempre que se valide previamente su precisión.
- Selección previa en sistemas de gestión de residuos urbanos: filtrado rápido de imágenes captadas por cámaras de contenedores para priorizar revisiones manuales.
- Generación de datasets etiquetados: uso del modelo como etiquetador preliminar para preanotar imágenes antes de una revisión humana, con la cautela de que no hay métricas publicadas que garanticen su fiabilidad.
- Integración en pipelines de investigación: como línea base (baseline) en experimentos de clasificación binaria de residuos, comparando su rendimiento con arquitecturas más modernas.
- Monitorización de puntos limpios: análisis periódico de imágenes para estimar la proporción de cada categoría en un contenedor o punto de recogida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye exactitud, precisión, recall, F1, matriz de confusión ni comparación con otros modelos. Tampoco se indica el conjunto de validación o test utilizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de una CNN pequeña en formato H5 con un repositorio de 0,1 GB, es razonable esperar un consumo de VRAM muy bajo (por debajo de 1 GB en la mayoría de configuraciones), aunque no se confirma en la documentación.
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA para TensorFlow es suficiente en principio, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100.
- Compatibilidad con GPU de consumo: sí, previsiblemente cabe en cualquier GPU de consumo e incluso en CPU, dado el tamaño reducido del artefacto.
- Opciones de despliegue: TensorFlow Serving, TensorFlow Lite (para móvil y edge), conversión a ONNX Runtime, o carga directa en Python con Keras. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas, ya que no hay métricas publicadas ni detalles de arquitectura. A modo orientativo, se comparan características estructurales con modelos genéricos de la misma categoría:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nishma24/waste-classification-model | CNN binaria (TensorFlow/Keras, H5) | no disponible | no aplica | MIT | Hugging Face |
| Modelos CNN de clasificación de residuos basados en MobileNet/ResNet | CNN preentrenada | no disponible | no aplica | variable | múltiples repositorios |
| Modelos de visión tipo ViT para clasificación de imágenes | Transformer de visión | no disponible | no aplica | variable | Hugging Face |

La comparación de rendimiento no es posible con los datos disponibles.

## Limitaciones y advertencias

- No hay métricas de evaluación publicadas: se desconoce la exactitud real del modelo y no debería usarse en producción sin una validación propia.
- No se documenta el dataset de entrenamiento, por lo que no se puede evaluar el sesgo respecto a condiciones de iluminación, ángulos, tipos de residuos o dominios de captura.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: al ser un clasificador binario, siempre devolverá una de las dos clases, incluso ante imágenes fuera de dominio.
- No se especifica la resolución de entrada esperada, lo que puede provocar errores si se alimenta con imágenes de tamaño incorrecto.
- Licencia MIT: permite uso comercial, modificación y redistribución, con la obligación de incluir el aviso de copyright y la licencia.
- El modelo no procesa texto ni mantiene contexto conversacional; no es adecuado para tareas de lenguaje.
- No se documenta compatibilidad con versiones concretas de TensorFlow, lo que puede causar problemas de carga en entornos con versiones recientes.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Nishma24/waste-classification-model
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
