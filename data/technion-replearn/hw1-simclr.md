# technion-replearn/hw1-simclr

## Resumen

`technion-replearn/hw1-simclr` no es un modelo de lenguaje, sino un repositorio de checkpoints de un trabajo practico de la asignatura de Representation Learning del Technion. Contiene siete redes neuronales convolucionales basadas en ResNet-18 adaptadas a imagenes de 32x32 del dataset CIFAR-10, entrenadas bajo tres paradigmas distintos: aprendizaje supervisado con distintos porcentajes de etiquetas (100%, 10% y 1%), un autoencoder convolucional sin etiquetas y tres variantes de SimCLR (aprendizaje contrastivo auto-supervisado) con temperaturas τ = 0.1, 0.5 y 1.0.

El objetivo del repositorio es didactico y comparativo: permite estudiar como se comporta un mismo encoder cuando se entrena con supervisión plena, con pocas etiquetas, mediante reconstruccion o mediante objetivos contrastivos. El encoder comun devuelve representaciones de 512 dimensiones, sobre las que se anaden cabezas especificas (clasificador lineal, decoder o projection head de 512 a 128).

Es relevante como material de referencia para experimentos de representation learning a pequena escala, no como modelo listo para produccion. El tamano del repositorio es de 0.3 GB, no tiene descargas ni likes, y no se declara licencia, pipeline ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 adaptada a 32x32 (conv1 3x3, sin max-pooling, fc eliminada) |
| Parametros totales | no disponible (ResNet-18 base con fc eliminada; cabezas adicionales segun variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 3x32x32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch `.pt` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El backbone es una ResNet-18 de torchvision modificada para CIFAR-10: la primera convolucion pasa de 7x7 con stride 2 a 3x3 con stride 1 y padding 1, se elimina el max-pooling inicial y se sustituye la capa fully connected por una identidad, de modo que la salida del encoder es un vector de 512 dimensiones. Sobre ese encoder se montan tres tipos de cabeza: un clasificador lineal `Linear(512, 10)` para las variantes supervisadas, un decoder convolucional (512 a 256x4x4, tres `ConvTranspose2d` con BatchNorm y ReLU, salida Sigmoid en [0, 1]) para el autoencoder, y una projection head `Linear(512, 512) -> ReLU -> Linear(512, 128)` para SimCLR.

Los datos de entrenamiento son exclusivamente CIFAR-10 (50.000 imagenes de entrenamiento de 32x32, 10 clases). Las variantes supervisadas usan el 100%, el 10% y el 1% de las etiquetas respectivamente. El autoencoder no usa etiquetas y se entrena con una perdida de reconstruccion de pixeles. Las tres variantes SimCLR tampoco usan etiquetas y se entrenan con la perdida NT-Xent sobre pares aumentados, variando la temperatura τ en {0.1, 0.5, 1.0}. No se documenta el numero de tokens ni de pasos de entrenamiento, la composicion exacta de los aumentos, el optimizador, el learning rate ni si hubo fases de ajuste fino. La model card solo proporciona el codigo de carga de los checkpoints.

## Capacidades

- Extraccion de representaciones de 512 dimensiones para imagenes de 32x32 (formato CIFAR-10).
- Clasificacion de 10 clases de CIFAR-10 mediante el clasificador lineal de las variantes supervisadas.
- Reconstruccion de imagenes de entrada a traves del decoder del autoencoder (salida en [0, 1]).
- Proyeccion de representaciones a un espacio de 128 dimensiones mediante la projection head de SimCLR, util para busqueda por similitud o evaluacion lineal.
- Aprendizaje auto-supervisado: las variantes SimCLR y el autoencoder no requieren etiquetas para producir representaciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues; es un modelo puramente visual y de clasificacion cerrada.

## Casos de uso

- Docencia y comparacion de paradigmas de representation learning: cargar las siete variantes y medir la accuracy de un clasificador lineal sobre las representaciones congeladas para contrastar supervisado pleno, supervisado con pocas etiquetas, autoencoder y SimCLR.
- Estudio de la sensibilidad a la temperatura en SimCLR: comparar las representaciones de τ = 0.1, 0.5 y 1.0 con la misma sonda lineal para analizar el efecto del hiperparametro en la calidad de las features.
- Experimentos de evaluacion lineal (linear probing): usar el encoder SimCLR congelado y entrenar solo un clasificador sobre CIFAR-10 para reproducir el protocolo estandar de evaluacion auto-supervisada.
- Reconstruccion y analisis de cuello de botella: emplear el autoencoder para estudiar que informacion retiene una representacion de 512 dimensiones y que se pierde en la reconstruccion de 32x32.
- Busqueda por similitud visual a pequena escala: extraer embeddings de 128 dimensiones con la projection head y construir un indice de vecinos mas cercanos sobre un subconjunto de CIFAR-10.
- Baseline para trabajos academicos: servir como referencia de bajo coste (0.3 GB, ResNet-18) en asignaturas o prototipos que comparen metodos de aprendizaje auto-supervisado antes de escalar a ResNet-50 o ImageNet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye accuracy de clasificacion, perdida de reconstruccion ni metricas de evaluacion lineal para ninguna de las siete variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un ResNet-18 con entrada 3x32x32 ocupa del orden de decenas de MB en FP32, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100, H100); tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas y en muchas integradas.
- Opciones de despliegue: PyTorch nativo (el codigo de la model card usa `torch.load` y `huggingface_hub.hf_hub_download`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| technion-replearn/hw1-simclr | ResNet-18 adaptada | no disponible | 3x32x32 | CIFAR-10, supervisado, autoencoder y SimCLR | no disponible | Hugging Face, 0 descargas |
| ResNet-18 torchvision (baseline) | ResNet-18 | ~11,2 M (con fc de 1000 clases) | 3x224x224 | ImageNet supervisado | BSD-3-Clause (torchvision) | Ampliamente disponible |
| SimCLR oficial (TensorFlow) | ResNet-50 | ~23,5 M (backbone) | 3x224x224 | ImageNet sin etiquetas | Apache-2.0 (repositorio de referencia) | GitHub de Google Research |

La comparativa es aproximada: el repositorio de Technion es un trabajo academico a escala CIFAR-10, mientras que los otros dos son referencias estandar a escala ImageNet. No se dispone de metricas comparables entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling ni agentes.
- Dominio muy restringido: solo CIFAR-10 (10 clases, imagenes de 32x32); no generaliza a otras resoluciones ni a otras tareas sin reentrenamiento.
- Sin licencia declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier uso fuera del ambito academico.
- Sin metricas publicadas: no hay evidencia documentada de accuracy ni de calidad de las representaciones, por lo que no se puede evaluar su rendimiento sin reproducir los experimentos.
- Riesgo de sobreajuste en las variantes con 1% y 10% de etiquetas, y de colapso de representaciones en SimCLR si la temperatura no es adecuada; no se documenta ninguna salvaguarda.
- Los checkpoints se cargan con `torch.load(..., weights_only=False)`, lo que implica riesgo de ejecucion de codigo si el archivo no es de confianza; conviene auditar los pesos antes de cargarlos en entornos de produccion.
- Sin sesgos documentados, pero al entrenarse solo con CIFAR-10 hereda los sesgos de composicion y etiquetado de ese dataset.
- No hay informacion sobre versiones de PyTorch, torchvision ni sobre reproducibilidad de los entrenamientos.

## Enlaces

- Hugging Face: https://huggingface.co/technion-replearn/hw1-simclr
- Model card del autor: incluida en la pagina de Hugging Face del repositorio
- Dataset CIFAR-10: https://www.cs.toronto.edu/~kriz/cifar.html
- Paper de SimCLR (Chen et al., 2020): https://arxiv.org/abs/2002.05709
- Paper de ResNet (He et al., 2015): https://arxiv.org/abs/1512.03385
- Repositorio de referencia de SimCLR: https://github.com/google-research/simclr
