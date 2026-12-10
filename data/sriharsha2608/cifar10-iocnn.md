# SriHarsha2608/cifar10-iocnn

## Resumen

CIFAR-10 IOC-NN es un clasificador de imagenes de tipo perceptron multicapa (fully connected) entrenado sobre el conjunto de datos CIFAR-10. Lo publica el usuario SriHarsha2608 en Hugging Face como parte de la asignacion 4 de la asignatura SMAI (pregunta 1), por lo que se trata de un artefacto academico mas que de un modelo orientado a produccion. La arquitectura es una red densa de tres capas con activacion ELU en las capas ocultas, con un total de 402.250 parametros.

El modelo resuelve la tarea de clasificacion de imagenes en 10 clases (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion) a partir de imagenes de 32x32 pixeles en color, es decir, vectores de entrada de 3072 dimensiones. Se entreno durante 100 epocas sobre las etiquetas limpias del conjunto de entrenamiento de CIFAR-10 (el autor indica p = 0, probablemente referido a un parametro de ruido de etiquetas). La precision final reportada en test es de 0,4571.

Su relevancia es limitada fuera del ambito docente: sirve como referencia de linea base para comparar con arquitecturas convolucionales o transformers de vision sobre el mismo dataset, y como ejemplo reproducible de entrenamiento y exportacion de pesos en varios formatos (PyTorch y NumPy). No dispone de model card detallada sobre datos de entrenamiento, sesgos o limitaciones, y el repositorio ocupa 0,0 GB segun la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (fully connected), 3072 -> 128 -> 64 -> 10, activacion ELU en capas ocultas |
| Parametros totales | 402.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagenes, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en float64 en PyTorch y NumPy) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state_dict de PyTorch, float64), `model.npz` (pesos NumPy, W con forma (n_in, n_out)) |

## Arquitectura y entrenamiento

La red es un perceptron multicapa completamente conectado con dos capas ocultas de 128 y 64 neuronas respectivamente, y una capa de salida de 10 neuronas correspondiente a las clases de CIFAR-10. La entrada se aplana a un vector de 3072 dimensiones (32x32x3). Las capas ocultas usan activacion ELU. El recuento de parametros (402.250) es coherente con esta topologia incluyendo sesgos: 3072x128 + 128 + 128x64 + 64 + 64x10 + 10 = 402.250.

El entrenamiento se realizo durante 100 epocas sobre las etiquetas limpias del conjunto de entrenamiento de CIFAR-10 (p = 0). El autor no detalla en la model card el optimizador, la tasa de aprendizaje, el tamano de lote ni si se aplico aumento de datos o regularizacion. Tampoco se especifica si hubo ajuste fino con RLHF/DPO (no aplica a un clasificador de este tipo). El repositorio incluye un fichero `preprocessing.npz` con la media y la desviacion tipica por columna, lo que indica que la normalizacion se calculo sobre el conjunto de entrenamiento y debe replicarse en inferencia.

## Capacidades

- Clasificacion de imagenes de 32x32 pixeles en color en una de las 10 clases de CIFAR-10.
- Inferencia determinista a partir de pesos exportados en PyTorch y NumPy.
- Reproducibilidad del preprocesado mediante `preprocessing.npz` (media y desviacion tipica por columna).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision avanzada, audio ni otras capacidades especiales.
- No soporta imagenes de resolucion distinta de 32x32 sin redimensionado previo.

## Casos de uso

- Linea base academica para comparar con CNN y transformers de vision sobre CIFAR-10: permite medir la ganancia de arquitecturas convolucionales frente a una red densa con la misma particion de datos.
- Docencia y ejercicios de aprendizaje profundo: el modelo y sus pesos en NumPy sirven para ilustrar el flujo completo de entrenamiento, preprocesado y exportacion.
- Pruebas de pipelines de inferencia ligeros: al tener 402.250 parametros, se puede ejecutar en CPU en milisegundos y validar integraciones de servicio sin coste de GPU.
- Verificacion de preprocesado: el fichero `preprocessing.npz` permite comprobar que una implementacion de inferencia replica exactamente la normalizacion usada en entrenamiento.
- Experimentos de cuantizacion y compresion: al ser un modelo pequeno, es util para estudiar el impacto de reducir precision (por ejemplo, de float64 a float32 o int8) en la precision de clasificacion.
- Reproduccion de resultados: con `model.pt` y `config.json` se puede reproducir la precision de test reportada (0,4571) y auditar el proceso de evaluacion.
- Prototipado de clasificadores de bajo coste en entornos educativos o de investigacion con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| CIFAR-10 test accuracy | 0,4571 | Precision final reportada por el autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB con pesos en float64 (402.250 parametros x 8 bytes); practicamente despreciable.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo, e incluso en CPU y en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo, NumPy (carga directa de `model.npz`), ONNX Runtime si se exporta, o TorchScript.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo, la inferencia por lote en CPU deberia situarse en el orden de microsegundos a milisegundos por imagen, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIFAR-10 IOC-NN | 402.250 | no aplica | 0,4571 | MIT | Hugging Face |
| ResNet-20 (referencia clasica) | ~0,27 M | no aplica | no disponible en la informacion proporcionada | no disponible | Implementaciones publicas |
| VGG-11 (referencia clasica) | ~9,2 M | no aplica | no disponible en la informacion proporcionada | no disponible | Implementaciones publicas |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Precision de test baja (0,4571), muy por debajo de clasificadores convolucionales modernos sobre CIFAR-10; no es adecuado para uso en produccion.
- Modelo puramente denso: no explota la estructura espacial de la imagen, lo que limita su capacidad de generalizacion.
- Entrada fija de 32x32x3; cualquier imagen distinta requiere redimensionado y normalizacion con la media y desviacion tipica de `preprocessing.npz`.
- No hay informacion sobre sesgos del dataset ni sobre la composicion de las clases mas alla de CIFAR-10.
- Riesgo de alucinacion no aplica (no genera texto), pero si de clasificaciones erroneas con alta confianza.
- Licencia MIT permite uso comercial, pero el modelo se publica como artefacto academico sin garantias.
- Repositorio de 0,0 GB y solo 8 descargas: no hay evidencia de validacion por parte de la comunidad.
- No se documentan hiperparametros de entrenamiento ni semillas, lo que dificulta la reproduccion exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SriHarsha2608/cifar10-iocnn
- Dataset CIFAR-10: https://www.cs.toronto.edu/~kriz/cifar.html
