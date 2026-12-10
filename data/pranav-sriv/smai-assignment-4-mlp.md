# Pranav-Sriv/smai-assignment-4-mlp

## Resumen

El modelo `Pranav-Sriv/smai-assignment-4-mlp` es un perceptron multicapa (MLP) de tres capas entrenado para clasificacion de imagenes sobre el conjunto de datos CIFAR-10. Lo desarrolla el usuario Pranav-Sriv en el contexto de una asignatura de Statistical Methods in Artificial Intelligence (SMAI), como parte de la cuarta practica de la asignatura. No es un modelo de lenguaje ni un transformer: es una red neuronal densa de tamano muy reducido, pensada como ejercicio academico y no como artefacto de produccion.

La arquitectura es [3072, 64, 10], es decir, una capa de entrada de 3072 dimensiones (imagenes RGB de 32x32 pixeles aplanadas), una unica capa oculta de 64 neuronas con activacion ReLU y una capa de salida de 10 logits correspondientes a las diez clases de CIFAR-10. El modelo se entrena con las 50.000 imagenes originales del conjunto de entrenamiento y se evalua con las 10.000 de test, alcanzando una precision final de 0,3849 en el epoch 100.

Su relevancia es limitada fuera del ambito docente: sirve como referencia basica de clasificacion de imagenes de baja resolucion, como ejemplo de reproducibilidad (semilla 11023, SGD con learning rate 0,05 y batch size 64) y como material de comparacion en el contexto de la asignatura. No dispone de model card con benchmarks frente a otros modelos, no declara licencia y no soporta tareas generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) denso: [3072, 64, 10] |
| Parametros totales | 197.322 (3072x64 + 64 + 64x10 + 10) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en float64 en `model.pt` y en `weights.npz`) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (state dict de PyTorch), `weights.npz` (NumPy), `preprocessing.npz` (media y desviacion tipica), `config.json` |

## Arquitectura y entrenamiento

El modelo es un MLP completamente conectado con una unica capa oculta de 64 unidades y activacion ReLU; la capa de salida es lineal (Identity) y devuelve logits. La entrada son imagenes CIFAR-10 de 32x32x3 aplanadas a 3072 valores, normalizadas con la media y la desviacion tipica del conjunto de entrenamiento, que se distribuyen en `preprocessing.npz`. El entrenamiento usa SGD con learning rate 0,05, batch size 64, semilla 11023 y 100 epocas sobre las 50.000 imagenes de entrenamiento originales de CIFAR-10.

La model card menciona ademas una variante IOC-NN en la que todos los pesos posteriores a la primera capa son no negativos, de modo que la convexidad se aplica a los logits; se trata de un experimento de interpretabilidad o de convexidad estructural, no de una innovacion de eficiencia. No se documentan tecnicas de regularizacion, aumento de datos, RLHF ni decodificacion especulativa. El modelo se distribuye en precision float64, lo que facilita la reproducibilidad numerica pero no esta optimizado para inferencia a gran escala.

## Capacidades

- Clasificacion de imagenes de 32x32x3 en las diez clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Prediccion por lotes mediante la funcion `predict` incluida en la model card, que acepta arrays NumPy de forma (N, 32, 32, 3) en orden HWC.
- Reproduccion exacta del entrenamiento y de la evaluacion gracias a la semilla fija y a los archivos de configuracion.
- Variante IOC-NN con restricciones de no negatividad en los pesos para analisis de convexidad de los logits.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision de alta resolucion, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Docencia y practicas de aprendizaje automatico: sirve como linea base minima para comparar arquitecturas mas complejas (CNN, ResNet) sobre CIFAR-10 en un curso universitario.
- Reproduccion de experimentos: al incluir semilla, configuracion y pesos en dos formatos, permite verificar resultados de forma exacta en entornos docentes o de investigacion.
- Prototipado rapido de pipelines de clasificacion: la funcion `predict` de la model card se puede integrar en un script de evaluacion de imagenes de 32x32 sin dependencias pesadas.
- Estudio de convexidad y restricciones de pesos: la variante IOC-NN permite analizar como afecta la no negatividad de los pesos a la forma de los logits.
- Pruebas de infraestructura de despliegue: por su tamano minimo (menos de 200.000 parametros) es util para validar pipelines de carga de pesos, preprocesado y serializacion antes de pasar a modelos mayores.
- Ejercicios de analisis de errores: con una precision de 0,3849 sobre CIFAR-10, es un caso claro para estudiar sobreajuste, capacidad limitada y confusion entre clases.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en test (CIFAR-10, 10.000 imagenes) | 0,3849 |
| Epocas de entrenamiento | 100 |
| Optimizador | SGD, learning rate 0,05 |
| Batch size | 64 |
| Semilla | 11023 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un modelo de lenguaje. La unica metrica documentada es la precision de test sobre CIFAR-10.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en float64; el cuello de botella es el propio framework, no el modelo.
- GPU recomendadas: cualquiera, incluida una GPU integrada; el modelo cabe holgadamente en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Opciones de despliegue: PyTorch nativo (recomendado por la model card), exportacion a NumPy mediante `weights.npz`, o conversion manual a ONNX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; para lotes pequenos la latencia vendra dominada por el preprocesado y la carga del framework, no por el calculo del MLP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pranav-Sriv/smai-assignment-4-mlp | 197.322 | no aplica | 0,3849 | no disponible | Hugging Face |
| MLP de referencia CIFAR-10 (ejercicios docentes) | variable | no aplica | tipicamente 0,35-0,45 | variable | multiple |
| CNN pequena tipo LeNet sobre CIFAR-10 | cientos de miles | no aplica | tipicamente 0,60-0,70 | variable | multiple |
| ResNet-18 sobre CIFAR-10 | 11,2 millones | no aplica | tipicamente 0,93-0,95 | MIT (implementaciones habituales) | multiple |

La comparativa con modelos de lenguaje no procede porque este artefacto no genera texto. Frente a una CNN pequena o una ResNet, el MLP presenta una precision notablemente inferior por su falta de sesgo inductivo convolucional, lo que es esperable y consistente con su proposito docente.

## Limitaciones y advertencias

- Precision limitada: 0,3849 en test sobre CIFAR-10, muy por debajo de arquitecturas convolucionales, lo que lo hace inadecuado para aplicaciones reales de vision.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribucion; conviene contactar con el autor antes de cualquier uso fuera del ambito academico.
- Sin model card extendida ni documentacion de sesgos: no hay analisis de sesgo por clase, de calibracion ni de robustez frente a perturbaciones.
- Riesgo de alucinacion no aplicable en el sentido de modelos generativos, pero si de predicciones erroneas con alta confianza en clases visualmente similares (por ejemplo, gato frente a perro).
- Limitacion de dominio: solo acepta imagenes de 32x32x3 en orden HWC y normalizadas con la media y desviacion tipica del entrenamiento; cualquier otra resolucion o distribucion requiere reentrenamiento.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje y no debe evaluarse con metricas de NLP.
- Formato de pesos en float64: incrementa el tamano en disco respecto a float32 sin mejorar la precision practica en produccion.
- Artefacto academico: no hay garantia de mantenimiento, versionado ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pranav-Sriv/smai-assignment-4-mlp
- Conjunto de datos CIFAR-10: https://www.cs.toronto.edu/~kriz/cifar.html
- Documentacion de PyTorch: https://pytorch.org/docs/stable/index.html
- Documentacion de huggingface_hub (snapshot_download): https://huggingface.co/docs/huggingface_hub
