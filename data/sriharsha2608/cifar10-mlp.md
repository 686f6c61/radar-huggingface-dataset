# SriHarsha2608/cifar10-mlp

## Resumen

CIFAR-10 MLP es un clasificador de imagenes de tipo perceptron multicapa (MLP) completamente conectado, desarrollado por el usuario SriHarsha2608 en el contexto de la asignacion 4 de la asignatura SMAI (presumiblemente "Statistical Methods in Artificial Intelligence"). El modelo resuelve la tarea de clasificacion de imagenes en las 10 clases del dataset CIFAR-10 y fue entrenado durante 100 epocas sobre las etiquetas limpias del conjunto de entrenamiento (con un parametro de ruido p = 0).

La arquitectura es una red densa de tres capas con dimensiones 3072 -> 128 -> 64 -> 10, activacion ReLU en las capas ocultas y un total de 402.250 parametros. La entrada de 3072 dimensiones corresponde a imagenes de 32x32 pixeles con 3 canales RGB aplanadas. El modelo alcanza una precision final de test de 0,4633, un resultado modesto que refleja las limitaciones de un MLP sin convoluciones para vision por computador.

Se trata de un modelo de proposito didactico, no de un modelo de lenguaje ni de un sistema de produccion. Su relevancia es limitada fuera del ambito academico: sirve como referencia basica de clasificacion de imagenes y como ejemplo de empaquetado de pesos en multiples formatos (PyTorch y NumPy). No dispone de pipeline de texto, tool calling ni capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) totalmente conectado: 3072 -> 128 -> 64 -> 10, activacion ReLU |
| Parametros totales | 402.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 3072 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch state_dict (`model.pt`, float64) y NumPy (`model.npz`) |

## Arquitectura y entrenamiento

El modelo es un MLP de tres capas densas con activacion ReLU en las capas ocultas. La capa de entrada recibe 3072 valores (imagenes CIFAR-10 de 32x32x3 aplanadas), seguida de dos capas ocultas de 128 y 64 neuronas y una capa de salida de 10 neuronas correspondientes a las clases de CIFAR-10. El repositorio incluye un fichero `preprocessing.npz` con la media y desviacion tipica por columna, lo que indica una normalizacion por caracteristica previa a la inferencia.

El entrenamiento se realizo durante 100 epocas sobre las etiquetas limpias del conjunto de entrenamiento de CIFAR-10 (p = 0, es decir, sin inyeccion de ruido en las etiquetas). No se documentan en la informacion disponible el tamano del lote, la tasa de aprendizaje, el optimizador ni si se aplicaron tecnicas de regularizacion como dropout o weight decay. Tampoco se indica si hubo aumento de datos. Los pesos se almacenan en float64, lo que sugiere que el entrenamiento se realizo en doble precision o que los pesos se convirtieron posteriormente.

## Capacidades

- Clasificacion de imagenes en las 10 clases de CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion.
- Entrada fija de imagenes RGB de 32x32 pixeles aplanadas a un vector de 3072 dimensiones.
- Salida de 10 logits (o probabilidades tras softmax) correspondientes a las clases.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking), vision general, audio ni ninguna capacidad especial mas alla de la clasificacion de imagenes de 32x32.

## Casos de uso

- Docencia y practicas academicas: el modelo sirve como referencia para comparar el rendimiento de un MLP frente a redes convolucionales en CIFAR-10, con una precision de 0,4633 que ilustra la brecha entre ambos enfoques.
- Clasificacion rapida de miniaturas de 32x32: en pipelines donde las imagenes se reducen previamente a 32x32, el modelo puede usarse como clasificador de baja latencia en CPU, dado su reducido numero de parametros (402.250).
- Baseline en experimentos de vision: util como punto de partida para medir mejoras al introducir capas convolucionales, aumento de datos o regularizacion.
- Pruebas de integracion de inferencia: al ofrecer pesos en formato PyTorch y NumPy, permite validar pipelines de carga de modelos y preprocesado en entornos de ensayo.
- Demostraciones educativas de preprocesado: el fichero `preprocessing.npz` permite ilustrar el efecto de la normalizacion por columna en el rendimiento de un clasificador.
- Prototipado de clasificadores embebidos: por su tamano reducido, puede desplegarse en dispositivos con recursos limitados para tareas de clasificacion muy acotadas, siempre aceptando su baja precision.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Precision en test CIFAR-10 | 0,4633 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB con los pesos en float64 (402.250 parametros x 8 bytes ≈ 3,2 MB), mas el espacio de activaciones, que es minimo.
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o integrada; no requiere aceleracion dedicada.
- Cabe en cualquier GPU de consumo e incluso en CPU sin problemas.
- Opciones de despliegue: inferencia directa con PyTorch (`model.pt`) o NumPy (`model.npz`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia de microsegundos a milisegundos en CPU para lotes pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precision CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIFAR-10 MLP (este modelo) | 402.250 | 3072 dimensiones (32x32x3) | 0,4633 | MIT | Hugging Face |
| ResNet-18 (referencia habitual) | ~11,2 M | 32x32x3 | no disponible en esta ficha | BSD-3 / MIT segun implementacion | Ampliamente disponible |
| VGG-11 (referencia habitual) | ~132 M | 32x32x3 | no disponible en esta ficha | CC BY 4.0 en algunos repositorios | Ampliamente disponible |

No se dispone de resultados de benchmarks de los modelos alternativos dentro de la informacion proporcionada; la comparativa se limita a parametros, formato de entrada y licencia.

## Limitaciones y advertencias

- Precision limitada: 0,4633 en test CIFAR-10, muy por debajo de lo que alcanzan arquitecturas convolucionales en la misma tarea.
- Un MLP sin convoluciones no explota la estructura espacial de las imagenes, lo que limita su capacidad de generalizacion.
- Entrada fija de 32x32x3: no acepta imagenes de mayor resolucion sin un redimensionado previo.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo con CIFAR-10, hereda los sesgos de ese dataset (clases balanceadas, imagenes de baja resolucion, dominio muy acotado).
- Riesgo de alucinacion: no aplica, ya que no es un modelo generativo.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el modelo carece de utilidad practica en produccion.
- Caveat importante: es un trabajo academico con 6 descargas y 0 likes; no hay evidencia de validacion externa ni de mantenimiento.
- Los pesos en float64 pueden requerir conversion a float32 para integraciones con frameworks que esperan precision simple.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SriHarsha2608/cifar10-mlp
- Dataset CIFAR-10: https://www.cs.toronto.edu/~kriz/cifar.html
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
