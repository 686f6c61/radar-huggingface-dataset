# Rajveer167/fashion-cnn-gan

## Resumen

Fashion MNIST DCGAN es un proyecto de generación de imágenes publicado por el usuario Rajveer167 en Hugging Face. Consiste en dos cuadernos de TensorFlow/Keras que implementan una DCGAN (Deep Convolutional Generative Adversarial Network) entrenada sobre el conjunto de datos Fashion MNIST para generar imágenes de ropa en escala de grises de 28x28 píxeles. Una de las variantes es una GAN convencional que genera imágenes a partir de ruido, mientras que la otra es una GAN condicional por clase que permite elegir cuál de las diez categorías de prendas generar.

El modelo no es un modelo de lenguaje ni un sistema multimodal de propósito general, sino un artefacto de investigación y aprendizaje centrado en la generación de imágenes de baja resolución. Su relevancia es fundamentalmente didáctica: documenta con detalle el proceso de entrenamiento, los hiperparámetros utilizados y, de forma notable, un fallo de colapso de modos (mode collapse) en la variante condicional, junto con la solución aplicada. El repositorio incluye pesos entrenados, resultados de 55 ejecuciones y un clasificador de evaluación.

La arquitectura es una DCGAN estándar con tamaño latente de 100 dimensiones, kernels de 4x4 en las convoluciones transpuestas con stride y 150 épocas de entrenamiento. El tamaño del repositorio es de 0.0 GB según los metadatos, aunque contiene archivos de pesos y resultados. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DCGAN (Deep Convolutional GAN), variante condicional por clase |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato Keras nativo) |
| Idiomas soportados | no aplica (generación de imágenes, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | Keras (.keras) |
| Tamano latente | 100 dimensiones |
| Resolucion de salida | 28x28 píxeles, escala de grises |
| Numero de clases | 10 (Fashion MNIST) |
| Epocas de entrenamiento | 150 |
| Batch size | 256 |
| Framework | TensorFlow 2.22 / Keras |
| Python | 3.12 |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema DCGAN clásico: un generador que transforma un vector de ruido latente de 100 dimensiones en una imagen de 28x28 en escala de grises mediante convoluciones transpuestas con stride y kernels de 4x4, y un discriminador convolucional que clasifica imágenes como reales o generadas. En la variante condicional, la etiqueta de clase se incorpora de dos formas: en el generador se embebe a 100 dimensiones y se multiplica por el ruido; en el discriminador se embebe a un mapa de 28x28 y se apila como un segundo canal de la imagen. El entrenamiento emplea Adam con una tasa de aprendizaje de 1e-4 en la variante simple y de 2e-4 con beta_1 = 0.5 en la condicional, junto con suavizado de etiquetas unilateral (etiqueta real fijada en 0.9).

El autor documenta un problema de colapso de modos en la primera versión condicional, que concatenaba un embedding de etiqueta de 50 dimensiones con el ruido y usaba beta_1 = 0.9 por defecto en Adam. El resultado era que cada clase producía una única imagen fija independientemente del ruido de entrada. La corrección consistió en pasar a Adam(2e-4, beta_1=0.5) y multiplicar el ruido por el embedding de etiqueta, aunque el autor señala que cambió ambas cosas a la vez y no ha aislado cuál fue determinante. El repositorio incluye además pesos de experimentos de un artículo: condicionamiento multiplicativo (funciona), concatenación de 50 dimensiones (colapsa) y un decodificador de VAE condicional, junto con métricas de 55 ejecuciones y un clasificador de características para FD, KID, precisión, recall y diversidad.

## Capacidades

- Generación de imágenes de ropa en escala de grises de 28x28 píxeles a partir de ruido aleatorio (variante simple).
- Generación condicionada por clase: selección explícita de una de las diez categorías de Fashion MNIST (variante condicional).
- Diez clases disponibles: camiseta, pantalón, jersey, vestido, abrigo, sandalia, camisa, zapatilla deportiva, bolso y botín.
- Entrenamiento y evaluación reproducibles mediante cuadernos Jupyter con etapas numeradas.
- Inclusión de un clasificador de características para el cálculo de métricas de evaluación (FD, KID, precisión, recall, diversidad).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión de entrada ni audio.

## Casos de uso

- Docencia y aprendizaje de GANs: el repositorio sirve como material didáctico para entender la construcción de una DCGAN en Keras, con cuadernos comentados y etapas de verificación antes del entrenamiento largo.
- Estudio del colapso de modos: la documentación del fallo en la variante condicional y su corrección constituye un caso práctico para investigar este fenómeno en GANs condicionales.
- Generación de datos sintéticos para aumento de datos: las imágenes generadas por clase pueden emplearse para aumentar conjuntos de datos de Fashion MNIST en tareas de clasificación de ropa de baja resolución.
- Reproducción de experimentos: los pesos y métricas de 55 ejecuciones permiten reproducir y comparar resultados de condicionamiento multiplicativo frente a concatenación.
- Prototipado rápido de pipelines GAN: el código en Keras con TensorFlow 2.22 puede adaptarse a otros conjuntos de datos de imágenes pequeñas para experimentar con arquitecturas generativas.
- Evaluación de métricas generativas: el clasificador de características incluido permite practicar el cálculo de FD, KID, precisión y recall en modelos generativos de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la información disponible. El autor indica que los resultados se juzgaron por inspección visual de ejecuciones individuales, sin métricas FID/KID, sin métricas de diversidad, sin múltiples semillas y sin ablaciones en la model card principal. El repositorio incluye métricas de 55 ejecuciones en el directorio `results/` y un clasificador de evaluación, pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de tamaño reducido (imágenes de 28x28, tamaño latente de 100) y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor probó con TensorFlow 2.22 en GPU y configura `CUDA_VISIBLE_DEVICES` en la etapa 0 del cuaderno.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido tamaño de la red y de las imágenes.
- Opciones de despliegue: TensorFlow/Keras nativo; los pesos se cargan desde archivos `.keras`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras GANs ni con modelos alternativos de generación de imágenes sobre Fashion MNIST.

## Limitaciones y advertencias

- Resolución muy baja: solo genera imágenes de 28x28 píxeles en escala de grises, insuficientes para aplicaciones de producción reales.
- Dominio restringido: únicamente las diez clases de Fashion MNIST.
- Evaluación insuficiente: los resultados se juzgaron por inspección visual de ejecuciones individuales, sin FID/KID, sin métricas de diversidad, sin múltiples semillas ni ablaciones.
- Confusión entre clases: camiseta, jersey y abrigo se parecen entre sí, y vestido es la clase más débil según el autor.
- Colapso de modos documentado en la variante condicional original; la corrección aplicada no está aislada, por lo que no se sabe con certeza qué cambio fue determinante.
- Riesgo de sobreajuste y de baja diversidad en las muestras generadas, dado el entrenamiento limitado y la ausencia de métricas de diversidad.
- Licencia MIT: permite uso comercial, pero el modelo carece de garantías y su idoneidad para producción es muy limitada.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rajveer167/fashion-cnn-gan
- Cuaderno DCGAN simple: `fashionmodel_dcgan.ipynb` (incluido en el repositorio)
- Cuaderno DCGAN condicional: `fashionmodel_dcgan_condition.ipynb` (incluido en el repositorio)
- Pesos de experimentos: `weights/multiply_seed0.keras`, `weights/concat50_seed0.keras`, `weights/cvae_decoder_seed0.keras`
- Clasificador de evaluación: `weights/eval_classifier.keras`
- Métricas de las 55 ejecuciones: directorio `results/`
- Conjunto de datos Fashion MNIST: https://github.com/zalandoresearch/fashion-mnist
