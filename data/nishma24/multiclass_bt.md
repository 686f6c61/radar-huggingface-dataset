# Nishma24/Multiclass_BT

## Resumen

MulticlassBT es un modelo de clasificacion de imagenes multiclase implementado como red neuronal convolucional (CNN) y distribuido en formato Keras/TensorFlow (`.h5`) bajo el identificador `Nishma24/Multiclass_BT` en Hugging Face. Lo desarrolla el usuario Nishma24 como proyecto academico de deep learning, segun indica la propia model card. No se trata de un modelo de lenguaje, sino de un clasificador de vision por computador pensado para asignar una etiqueta entre varias clases a una imagen de entrada.

El repositorio ocupa aproximadamente 0,1 GB e incluye el peso entrenado `multiclassBT.h5`, un script `app.py` con interfaz Streamlit, un `requirements.txt` y el `README.md`. La model card no documenta la arquitectura exacta de la CNN, el numero de parametros, el dataset de entrenamiento, el numero de clases ni las metricas obtenidas, por lo que la ficha se limita a los datos verificables en la informacion proporcionada.

Su relevancia es limitada fuera del ambito academico: no hay pipeline declarado en Hugging Face, cero descargas y cero likes en el momento de la consulta, y no se especifica licencia ni idiomas. Sirve como ejemplo reproducible de un flujo completo de clasificacion de imagenes con TensorFlow/Keras y despliegue ligero mediante Streamlit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) implementada en TensorFlow/Keras; capas concretas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes; etiquetas no documentadas) |
| Licencia | no disponible |
| Formato de pesos | HDF5 de Keras (`.h5`) |
| Tamano del repositorio | ~0,1 GB |
| Pipeline declarado en Hugging Face | no disponible |
| Framework | TensorFlow / Keras |
| Interfaz de demo | Streamlit (`app.py`, `sdk_version: 1.40.0`) |
| Dependencias | Python, TensorFlow, Keras, NumPy, Pillow, Streamlit |

## Arquitectura y entrenamiento

La model card describe el modelo como una CNN para clasificacion multiclase de imagenes, cargada con `tf.keras.models.load_model("multiclassBT.h5", compile=False)`. No se detalla el numero de capas convolucionales, filtros, funciones de activacion, capas de pooling ni la cabeza de clasificacion. Tampoco se indica el numero de clases de salida ni la forma de la entrada esperada.

No hay informacion sobre el dataset de entrenamiento, el numero de imagenes, el reparto train/validation/test, el numero de epocas, la funcion de perdida o el optimizador empleados. Tampoco se menciona ningun proceso de aumento de datos, regularizacion, ajuste fino ni tecnicas de destilacion o cuantizacion. El proyecto se presenta explicitamente como un trabajo academico.

## Capacidades

- Clasificacion de imagenes multiclase: asigna una etiqueta entre varias clases a una imagen de entrada.
- Carga directa en TensorFlow/Keras mediante `tf.keras.models.load_model`, lo que facilita su reutilizacion en scripts de Python.
- Integracion con una demo web basada en Streamlit (`app.py`) para subir imagenes y obtener predicciones.
- Preprocesado de imagenes con Pillow y manejo de arrays con NumPy, segun las dependencias declaradas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multimodales mas alla de la vision.
- No se documentan capacidades multilingues ni etiquetas de salida en idiomas concretos.

## Casos de uso

- Clasificacion de imagenes en un proyecto academico: el modelo se carga con `tf.keras.models.load_model` y se aplica a un lote de imagenes para obtener etiquetas, lo que permite demostrar un flujo completo de entrenamiento y evaluacion con TensorFlow/Keras.
- Demo interactiva en Streamlit: el archivo `app.py` levanta una interfaz donde el usuario sube una imagen y recibe la clase predicha, adecuado para presentaciones de trabajos de fin de asignatura o TFG.
- Prototipado rapido de clasificadores de vision: al estar en formato `.h5` de Keras, se puede integrar en notebooks de investigacion para comparar con otras CNN sin necesidad de reentrenar.
- Base para transferencia de aprendizaje: los pesos pueden servir como punto de partida para reentrenar la cabeza de clasificacion en un dominio distinto, aunque no se documenta la arquitectura interna para saber que capas congelar.
- Evaluacion comparativa de modelos de vision en docencia: sirve como referencia de una CNN entrenada desde cero frente a modelos preentrenados tipo ResNet o EfficientNet.
- Despliegue ligero en entornos con recursos limitados: al ocupar el repositorio unos 0,1 GB, cabe en una CPU o en una GPU consumer para inferencia puntual, sin requisitos de memoria elevados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye exactitud, precision, recall, F1, matriz de confusion ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa ~0,1 GB, por lo que el peso del modelo es pequeno y probablemente quepa en cualquier GPU consumer, aunque no se confirma el tamano exacto del `.h5`.
- GPU recomendadas: no disponible; por el tamano del proyecto, cualquier GPU con soporte CUDA para TensorFlow (por ejemplo, RTX 3060 o superior) seria suficiente, pero no hay datos oficiales.
- Cabe en consumer GPU: si, previsiblemente, dado el tamano del repositorio, aunque no se especifica.
- Opciones de despliegue: carga nativa con TensorFlow/Keras (`tf.keras.models.load_model`), demo con Streamlit (`app.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo `.h5` de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica la tarea concreta (numero de clases, dominio de las imagenes) ni la arquitectura interna, por lo que no es posible establecer una comparativa rigurosa con alternativas como ResNet, EfficientNet o MobileNet. Como referencia generica de categoria (CNN de clasificacion de imagenes en Keras), se podria comparar con modelos preentrenados de `tf.keras.applications`, pero no hay datos de rendimiento de MulticlassBT para hacerlo.

## Limitaciones y advertencias

- No se especifica licencia: no hay autorizacion explicita para uso comercial ni para redistribucion, lo que impide su adopcion en produccion sin consultar al autor.
- No se documenta el dataset de entrenamiento ni el numero de clases, por lo que se desconocen sesgos de dominio y posibles desequilibrios de clase.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas: al no haber metricas publicadas, no se puede estimar la fiabilidad de las predicciones.
- No hay informacion sobre la forma de entrada esperada (resolucion, canales, normalizacion), lo que puede provocar errores al integrar el modelo sin inspeccionar el `.h5`.
- El modelo se declara como proyecto academico, sin mantenimiento ni soporte documentado; el repositorio tiene cero descargas y cero likes.
- No se declara pipeline en Hugging Face, por lo que no se puede usar con `transformers` ni con APIs estandar de inferencia.
- No aplica a tareas de lenguaje, agentes ni tool calling; su uso esta restringido a clasificacion de imagenes.
- No se indica compatibilidad con versiones concretas de TensorFlow/Keras, lo que puede causar problemas al cargar el `.h5` en versiones recientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nishma24/Multiclass_BT
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion proporcionada.
