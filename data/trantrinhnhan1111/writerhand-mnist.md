# TranTrinhNhan1111/WriteRHand-MNIST

## Resumen

WriteRHand-MNIST es una colección de clasificadores de imágenes de 28x28 píxeles implementados desde cero con NumPy (usando PyTorch únicamente como librería de tensores, sin autograd, sin `nn.Module` y sin `F.conv2d`) para un curso universitario de reconocimiento de patrones. El autor, TranTrinhNhan1111, entrena seis algoritmos clásicos de forma separada sobre tres conjuntos de datos: MNIST, Fashion-MNIST y EMNIST Digits, y publica cada uno también en una variante aumentada con rotaciones de hasta 30 grados, desplazamientos y escalados.

No se trata de un modelo de lenguaje ni de un transformer: son clasificadores de dígitos y prendas de vestir exportados a ONNX, con un contrato de entrada de 784 valores en [0, 1] y salida de 10 probabilidades. Su interés es fundamentalmente didáctico y de ingeniería: documenta con detalle las métricas de precisión, F1 macro, tiempo de entrenamiento y latencia de inferencia en CPU para cada algoritmo, lo que permite comparar el coste y la precisión de enfoques clásicos frente a una red convolucional.

La relevancia actual es acotada pero clara para quien quiera un banco de pruebas reproducible de clasificadores ligeros en el navegador, ya que el autor mantiene una demo en vivo y un explorador de ejecución del modelo. El repositorio ocupa 0,1 GB y la licencia es "unspecified-educational", lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seis clasificadores independientes: Gaussian Naive Bayes, regresión softmax, SVM lineal one-vs-rest, MLP con ReLU, CNN con dos etapas Conv-ReLU-MaxPool y AdaBoost (SAMME) |
| Parametros totales | no disponible (varía por modelo; no se publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 784 píxeles, 28x28) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | unspecified-educational (licencia "other" de carácter educativo) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El paquete contiene doce artefactos: seis algoritmos base y sus seis variantes aumentadas. La CNN consta de dos etapas de convolución con ReLU y max pooling seguidas de una cabeza lineal, con convolución im2col, pooling y retropropagación escritos a mano. El MLP es una red totalmente conectada con ReLU, retropropagación manual, SGD con momento y parada temprana. El SVM lineal usa hinge loss y descenso subgradiente por mini-lotes con regularización L2, y devuelve puntuaciones en lugar de probabilidades. AdaBoost emplea la variante multiclase SAMME sobre árboles de decisión con histogramas ponderados. Gaussian Naive Bayes modela verosimilitudes gaussianas por clase y por píxel con parámetros MLE e inferencia en espacio logarítmico.

El entrenamiento se realizó sobre tres datasets de 28x28: MNIST, Fashion-MNIST y EMNIST Digits, con una partición de 50.000 imágenes de entrenamiento, 10.000 de validación estratificada (semilla 42) y 10.000 de test oficial. La normalización se calculó solo sobre la porción de entrenamiento (media 0,130635 y desviación 0,308079 para MNIST; media 0,285887 y desviación 0,352934 para Fashion-MNIST). La variante aumentada añade rotaciones aleatorias de hasta 30 grados, desplazamientos y escalados. Los hiperparámetros se seleccionaron exclusivamente sobre la validación y la precisión de test se reporta una sola vez para la configuración final. El entrenamiento se ejecutó en CPU (Intel Core i7-13620H de 13ª generación, 16 hilos lógicos).

## Capacidades

- Clasificación de imágenes de 28x28 píxeles en escala de grises, con 10 clases de salida.
- Dígitos del 0 al 9 para los modelos entrenados con MNIST y EMNIST Digits.
- Prendas de vestir para los modelos entrenados con Fashion-MNIST (camiseta, pantalón, jersey, vestido, abrigo, sandalia, camisa, zapatilla, bolso y botín).
- Salida de probabilidades por clase en el grafo ONNX, con estandarización interna de la entrada.
- Salidas opcionales de tensores intermedios para el explorador de ejecución, sin alterar las probabilidades finales.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No incorpora modo de razonamiento ni etiquetas think.

## Casos de uso

- Docencia de reconocimiento de patrones: comparar en una misma práctica la precisión y el coste de Naive Bayes, regresión softmax, SVM, MLP, CNN y AdaBoost sobre el mismo conjunto de datos, con métricas de entrenamiento y latencia ya medidas.
- Demostración de inferencia en el navegador: los ficheros ONNX se ejecutan en la demo en vivo del autor, lo que permite ilustrar el despliegue cliente sin servidor para un clasificador de 784 entradas.
- Prototipado de OCR de dígitos manuscritos: los modelos de MNIST y EMNIST sirven como línea base rápida antes de invertir en un OCR de producción, aunque el propio autor advierte que no están pensados para ello.
- Clasificación de prendas en un pipeline educativo: los modelos de Fashion-MNIST permiten montar un ejemplo completo de preprocesado, normalización y predicción con 10 clases de ropa.
- Estudio de aumento de datos: las variantes aumentadas con rotaciones, desplazamientos y escalados permiten medir el efecto del data augmentation sobre cada algoritmo de forma controlada.
- Análisis de compromiso precisión-latencia: con latencias de 0,010 ms para la regresión softmax y 18,705 ms para AdaBoost en una sola imagen, se puede discutir qué familia elegir según el presupuesto computacional.
- Referencia para implementaciones desde cero: el código del repositorio sirve como material de estudio para escribir retropropagación, im2col y boosting sin frameworks de alto nivel.

## Benchmarks y rendimiento

Resultados medidos en CPU (Intel Core i7-13620H, 16 hilos lógicos) sobre el split de test oficial de MNIST:

| Modelo | Train acc % | Val acc % | Test acc % | Test macro-F1 % | Entrenamiento (s) | Latencia 1 imagen (ms) |
|---|---|---|---|---|---|---|
| Gaussian NB | 80,13 | 79,67 | 81,32 | 81,16 | 0,4 | 0,076 |
| Softmax regression | 93,62 | 92,15 | 92,52 | 92,42 | 12,7 | 0,010 |
| MLP | 99,87 | 98,18 | 98,24 | 98,23 | 11,0 | 0,042 |
| AdaBoost-SAMME | 100,00 | 97,59 | 97,60 | 97,58 | 817,9 | 18,705 |
| CNN | 99,40 | 98,65 | 98,80 | 98,79 | 143,0 | 0,315 |

Resultados medidos en CPU sobre el split de test oficial de Fashion-MNIST (la información disponible se interrumpe tras la fila de regresión softmax):

| Modelo | Train acc % | Val acc % | Test acc % | Test macro-F1 % | Entrenamiento (s) | Latencia 1 imagen (ms) |
|---|---|---|---|---|---|---|
| Gaussian NB | 67,66 | 68,22 | 67,27 | 66,03 | 0,7 | 0,128 |
| Softmax regression | 87,27 | 85,83 | no disponible | no disponible | no disponible | no disponible |
| MLP | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| AdaBoost-SAMME | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| CNN | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks para EMNIST Digits ni para las variantes aumentadas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; son modelos ONNX de clasificación de imágenes de tamaño reducido (el repositorio completo ocupa 0,1 GB, incluyendo doce artefactos).
- GPU recomendadas: no se requieren; el autor reporta todas las métricas en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU de portátil; el entrenamiento se realizó en un Intel Core i7-13620H.
- Opciones de despliegue: ONNX Runtime en cliente o servidor, ejecución en navegador mediante la demo del autor y el explorador de ejecución.
- Latencia estimada: entre 0,010 ms (regresión softmax) y 18,705 ms (AdaBoost) por imagen en la CPU de referencia para MNIST; 0,128 ms para Gaussian NB en Fashion-MNIST.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Test acc MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WriteRHand-MNIST (CNN) | CNN clásica desde cero, ONNX | no disponible | no aplica (784 píxeles) | 98,80 % | unspecified-educational | Hugging Face y GitHub |
| WriteRHand-MNIST (MLP) | MLP desde cero, ONNX | no disponible | no aplica (784 píxeles) | 98,24 % | unspecified-educational | Hugging Face y GitHub |
| WriteRHand-MNIST (AdaBoost) | AdaBoost SAMME, ONNX | no disponible | no aplica (784 píxeles) | 97,60 % | unspecified-educational | Hugging Face y GitHub |
| LeNet-5 (referencia histórica) | CNN | no disponible | no aplica (32x32) | no disponible en esta información | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables de terceros en la información proporcionada; la comparación se limita a las variantes internas del propio paquete.

## Limitaciones y advertencias

- Los modelos son educativos y no están pensados para OCR de producción; el propio autor lo indica de forma explícita.
- Cada modelo solo es válido para el dataset con el que fue entrenado: los de Fashion-MNIST predicen clases de ropa y los de MNIST/EMNIST predicen dígitos, sin garantía de transferencia entre dominios.
- La robustez ante dibujos hechos a mano es limitada, aunque se recortan y centran con la receta de MNIST.
- Gaussian Naive Bayes es débil por diseño debido a la suposición de independencia entre píxeles.
- Las puntuaciones de AdaBoost son proporciones de voto ponderado, no probabilidades calibradas.
- La licencia "unspecified-educational" no está estandarizada y puede impedir o condicionar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- No se documentan sesgos ni riesgos de alucinación porque no es un modelo generativo; el riesgo relevante es la clasificación errónea fuera de la distribución de entrenamiento.
- No hay información sobre cuantización, lo que limita las opciones de optimización para despliegue en dispositivos muy restringidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TranTrinhNhan1111/WriteRHand-MNIST
- Repositorio de código, tests e informe: https://github.com/TranTrinhNhan1/WriteRHand
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Dataset Fashion-MNIST: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
- Documentación del contrato de traza (referenciada en la model card): docs/TRACE_CONTRACT.md dentro del repositorio de código
- Demo en vivo y explorador de ejecución del modelo: no disponible como URL directa en la información proporcionada
