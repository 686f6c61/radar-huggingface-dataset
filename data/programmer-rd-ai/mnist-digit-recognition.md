# Programmer-RD-AI/mnist-digit-recognition

## Resumen

MNIST CNN es un clasificador de imágenes de dígitos manuscritos (0-9) desarrollado por Programmer-RD-AI. Se trata de una red neuronal convolucional de 47.418 parámetros entrenada específicamente sobre el conjunto de datos MNIST, diseñada para una única tarea: clasificar una imagen de 28x28 píxeles en escala de grises como uno de los diez dígitos posibles. No es un modelo de lenguaje ni un modelo generativo; es un clasificador discriminativo de propósito muy acotado.

El modelo se publica como una implementación de referencia en PyTorch con pesos en formato safetensors, licencia Apache 2.0 y un pipeline de `image-classification`. Su relevancia es fundamentalmente educativa y de referencia: sirve como punto de partida reproducible para quien quiera entender el flujo completo de entrenamiento, evaluación y despliegue de un modelo convolucional pequeño, con métricas transparentes y un script de inferencia autocontenido.

La arquitectura sigue el esquema clásico de tres bloques Conv-MaxPool-BatchNorm-ReLU seguidos de una cabeza MLP de dos capas. Los pesos publicados son un reentrenamiento de diciembre de 2026, no los originales del proyecto en GitHub. El modelo alcanza un 99,31% de precisión sobre las 10.000 imágenes del conjunto de test oficial de MNIST.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN: 3 bloques Conv-MaxPool-BatchNorm-ReLU + cabeza MLP de 2 capas |
| Parámetros totales | 47.418 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes de 28x28) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (código del modelo en `model.py`) |

## Arquitectura y entrenamiento

La red es una CNN secuencial compuesta por tres bloques convolucionales, cada uno con una convolución, una operación de max pooling, normalización por lotes y activación ReLU. La salida de estos bloques se aplana y se pasa por una cabeza MLP de dos capas que produce diez logits, uno por dígito. El modelo se define en el fichero `model.py` del repositorio y expone un método `from_pretrained` para cargar los pesos desde Hugging Face.

El entrenamiento se realizó sobre MNIST de Torchvision con un split de 55.000 imágenes de entrenamiento y 5.000 de validación extraídas del conjunto de entrenamiento oficial, manteniendo las 10.000 del test oficial para evaluación. Se usó semilla 42, 12 épocas, tamaño de lote 128, optimizador AdamW con tasa de aprendizaje inicial 0,001 y weight decay 0,0001, programación de tasa de aprendizaje con cosine annealing y pérdida de entropía cruzada. El preprocesado escala los píxeles a [0, 1] y normaliza con media 0,1307 y desviación típica 0,3081. El checkpoint seleccionado fue el de la época 12, con 99,22% de precisión en validación. El entrenamiento completo se ejecutó en una única NVIDIA RTX 3060 de 12 GB en 26,46 segundos, incluyendo validación y escritura de checkpoints.

## Capacidades

- Clasificación de imágenes de un único dígito manuscrito (0-9) en escala de grises de 28x28 píxeles.
- Inferencia sobre CPU o GPU mediante PyTorch, con carga de pesos vía `safetensors` y `huggingface_hub`.
- Preprocesado integrado en el ejemplo de la model card: conversión a escala de grises, redimensionado a 28x28, conversión a tensor y normalización con media 0,1307 y desviación 0,3081.
- Salida de diez logits que permiten obtener la clase predicha mediante `argmax` y, opcionalmente, una distribución de probabilidad vía softmax.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general ni audio.
- No tiene capacidades multilingües: no procesa texto.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Docencia y tutoriales de visión por computador: el modelo sirve como ejemplo mínimo y reproducible para explicar el ciclo completo de entrenamiento, validación, selección de checkpoint y evaluación sobre un dataset estándar, con tiempos de entrenamiento por debajo de un minuto en una GPU de consumo.
- Prueba de pipelines de despliegue: al ser un modelo de 47.418 parámetros, es útil para validar integraciones de `safetensors`, `huggingface_hub` y PyTorch en entornos de CI antes de mover modelos mayores.
- Prototipado de sistemas de reconocimiento de dígitos en formularios escaneados: si las imágenes se capturan con las mismas convenciones que MNIST (dígito centrado, claro sobre fondo oscuro, recorte ajustado), el modelo puede etiquetar dígitos individuales con una precisión del 99,31% en el dominio de evaluación.
- Componente de un pipeline OCR más amplio: combinado con un detector de regiones y un segmentador de dígitos, puede clasificar cada recorte como paso intermedio, siempre que el preprocesado reproduzca la normalización de MNIST.
- Verificación de calidad de datos de entrenamiento: sirve como referencia para comprobar que un pipeline de preprocesado propio produce entradas compatibles con un clasificador entrenado sobre MNIST, comparando predicciones sobre imágenes de test conocidas.
- Benchmarking de infraestructura: por su tamaño y su tiempo de entrenamiento de 26,46 segundos, es adecuado para medir latencia de carga de pesos, tiempo de arranque de contenedores y throughput de inferencia en CPU sin que el modelo domine la medición.
- Demostraciones interactivas: la inferencia en CPU y el script autocontenido permiten desplegar una demo web o de notebooks sin GPU ni dependencias pesadas más allá de PyTorch y Torchvision.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| MNIST CNN | MNIST | test | Accuracy | 0,9931 (99,31%) |

Desglose por dígito declarado por el autor sobre las 10.000 imágenes del test oficial:

| Dígito | Correctas | Imágenes de test | Precisión |
|---:|---:|---:|---:|
| 0 | 979 | 980 | 99,90% |
| 1 | 1.135 | 1.135 | 100,00% |
| 2 | 1.028 | 1.032 | 99,61% |
| 3 | 1.003 | 1.010 | 99,31% |
| 4 | 973 | 982 | 99,08% |
| 5 | 885 | 892 | 99,22% |
| 6 | 945 | 958 | 98,64% |
| 7 | 1.018 | 1.028 | 99,03% |
| 8 | 970 | 974 | 99,59% |
| 9 | 995 | 1.009 | 98,61% |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que además no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Con 47.418 parámetros en precisión de 32 bits, los pesos ocupan aproximadamente 190 KB, y el pico de memoria lo determina el framework, no el modelo.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el entrenamiento se realizó en una NVIDIA RTX 3060 de 12 GB en 26,46 segundos. Para inferencia, una GTX 1650 o superior es más que suficiente.
- Cabe en cualquier GPU de consumo e incluso en CPU sin problemas de rendimiento apreciables.
- Opciones de despliegue: PyTorch nativo con carga vía `safetensors` y `huggingface_hub`, tal como muestra la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes de este tamaño.
- Latencia y throughput estimados: no disponibles de forma numérica en la información proporcionada; por el tamaño del modelo, la latencia por imagen en CPU es del orden de milisegundos y el throughput está limitado por el preprocesado y el bucle de inferencia, no por la red.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Precisión en MNIST test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MNIST CNN (este modelo) | 47.418 | Clasificación de dígitos | 99,31% (declarado) | Apache 2.0 | Hugging Face |
| LeNet-5 clásico | ~60.000 | Clasificación de dígitos | ~99,0% (referencia histórica) | no disponible | Implementaciones múltiples |
| MLP simple sobre MNIST | ~100.000-200.000 | Clasificación de dígitos | ~98% (referencia típica) | no disponible | Implementaciones múltiples |

No se dispone en la información proporcionada de comparativas verificadas con otros modelos publicados en Hugging Face para esta misma tarea; los valores de las alternativas son referencias generales de la literatura y no resultados medidos en las mismas condiciones.

## Limitaciones y advertencias

- Dominio muy restringido: solo se evaluó sobre MNIST. Imágenes de cámara, recortes con convenciones distintas de contraste o imágenes con varios dígitos pueden producir predicciones incorrectas.
- Convención de entrada estricta: se esperan dígitos centrados, claros sobre fondo oscuro y de 28x28 píxeles tras el preprocesado con media 0,1307 y desviación 0,3081. Desviarse de esta convención degrada la precisión sin aviso.
- Clasificación forzada: toda entrada recibe una etiqueta de 0 a 9, incluidas imágenes en blanco y no dígitos. No hay clase de rechazo ni umbral de confianza incorporado; si se necesita, debe añadirse externamente sobre los logits.
- Sesgos conocidos: no se documentan análisis de sesgo. Al entrenarse solo con MNIST, hereda las características de ese dataset (estilos de escritura, demografía y condiciones de captura), y no se garantiza su comportamiento en poblaciones o estilos de escritura no representados.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe el riesgo de asignar un dígito con alta confianza a una imagen que no lo contiene.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y conservación del aviso de licencia; no se documentan restricciones adicionales.
- Los pesos publicados son un reentrenamiento de diciembre de 2026, no los originales del proyecto en GitHub; los resultados pueden diferir de los de la implementación original.
- La precisión del 99,31% está declarada por el autor y marcada como no verificada en el model-index; conviene reproducirla antes de usarla como referencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Programmer-RD-AI/mnist-digit-recognition
- Proyecto original en GitHub: https://github.com/prdai/mnist-digit-recognition
