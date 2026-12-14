# technion-replearn/hw1-checkpoints

## Resumen

`technion-replearn/hw1-checkpoints` es un repositorio de puntos de control (checkpoints) de redes ResNet-18 entrenadas sobre CIFAR-10 en el contexto de un trabajo practico de la asignatura de Representation Learning del Technion. No se trata de un modelo generativo de lenguaje, sino de un conjunto de siete archivos `.pt` de PyTorch que contienen encoders convolucionales y sus cabezas asociadas (clasificador lineal, decodificador o proyeccion contrastiva), tal como se describe en la model card.

El repositorio cubre tres paradigmas de aprendizaje: entrenamiento supervisado con distintos porcentajes de etiquetas (100 %, 10 % y 1 %), un autoencoder convolucional sin etiquetas y tres variantes de SimCLR con temperatura τ = 0.1, 0.5 y 1.0. Todos comparten la misma arquitectura de encoder ResNet-18 adaptada a entradas de 32×32 píxeles, con la primera convolucion reducida a 3×3 y la capa de max-pooling eliminada, de forma que la salida es un vector de 512 dimensiones.

Es relevante como material didactico y como referencia reproducible para comparar representaciones aprendidas de forma supervisada frente a auto-supervisada en un dataset pequeno (CIFAR-10). Su tamano total es de 0.3 GB, no declara licencia y no incluye pipeline ni idiomas, lo que lo aleja de un uso en produccion y lo acerca a un recurso de investigacion y docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 adaptada (conv 3×3, sin max-pooling, salida 512-d) |
| Parametros totales | no disponible (ResNet-18 estandar ronda 11,2 M; el repo no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 3×32×32) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch `.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch, `torch.load` con `weights_only=False`) |

## Arquitectura y entrenamiento

El encoder es un ResNet-18 de torchvision modificado: `conv1` pasa a ser una convolucion 3×3 con stride 1 y padding 1, `maxpool` se sustituye por `nn.Identity()` y `fc` se reemplaza por `nn.Identity()`, de modo que la salida es un vector de 512 dimensiones. Sobre esa representacion se anaden cabezas especificas segun el checkpoint: un clasificador lineal `Linear(512, 10)` en los supervisados, un decodificador convolucional (512 → 256×4×4 → 128×8×8 → 64×16×16 → 3×32×32 con sigmoide) en el autoencoder, y una cabeza de proyeccion `Linear(512, 512) → ReLU → Linear(512, 128)` en SimCLR.

El dataset de entrenamiento es CIFAR-10 (60 000 imagenes de 32×32 en 10 clases). Los checkpoints supervisados se entrenaron con el 100 %, 10 % y 1 % de las etiquetas respectivamente, mientras que el autoencoder y las tres variantes de SimCLR no usan etiquetas. Las variantes SimCLR se diferencian en la temperatura τ del objetivo contrastivo (0.1, 0.5 y 1.0). La model card no especifica numero de epocas, optimizador, aumentos de datos ni detalles del objetivo de reconstruccion, por lo que esos hiperparametros quedan como no disponibles.

## Capacidades

- Extraccion de caracteristicas visuales: cualquier encoder produce un vector de 512 dimensiones a partir de una imagen de 3×32×32 normalizada con las estadisticas de CIFAR-10.
- Clasificacion de imagenes CIFAR-10 en 10 clases mediante los checkpoints supervisados (`logits = classifier(encoder(x))`).
- Reconstruccion de imagenes con el autoencoder (`decoder(encoder(x))` devuelve pixeles en [0, 1]).
- Aprendizaje de representaciones auto-supervisado: las variantes SimCLR permiten obtener representaciones y proyecciones de 128 dimensiones.
- Evaluacion comparativa de regimenes de supervisión (100 %, 10 %, 1 %, sin etiquetas) sobre una misma arquitectura.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.
- No dispone de modo thinking, vision a alta resolucion, audio ni otras modalidades.

## Casos de uso

- Docencia y practicas de representation learning: el repositorio sirve como material de partida para que estudiantes carguen encoders preentrenados y comparen curvas de accuracy segun el porcentaje de etiquetas.
- Baseline supervisado en CIFAR-10: usar `load_supervised(1.0)` como referencia fuerte y `load_supervised(0.01)` como referencia de regimen de pocas etiquetas en experimentos de semi-supervisión.
- Evaluacion de transferencia lineal: congelar el encoder de SimCLR y entrenar solo un clasificador lineal encima para medir la calidad de la representacion auto-supervisada, comparando τ = 0.1, 0.5 y 1.0.
- Estudio de autoencoders como preentrenamiento: emplear `load_autoencoder()` para analizar la calidad de las reconstrucciones y la utilidad de las representaciones latentes frente a SimCLR.
- Reproducibilidad de experimentos: los scripts de carga incluidos en la model card permiten reconstruir exactamente las arquitecturas y verificar resultados en un entorno nuevo.
- Prototipado rapido en CPU o GPU de gama baja: al tratarse de ResNet-18 sobre 32×32, la inferencia es ligera y cabe en cualquier GPU consumer, lo que facilita demos en portatiles.
- Analisis de sensibilidad a la temperatura en contraste: usar las tres variantes SimCLR para estudiar como τ afecta a la separacion de clases en el espacio de proyeccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un ResNet-18 en fp32 ocupa del orden de decenas de MB de pesos y activaciones pequenas para lotes moderados, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requiere hardware especifico; funciona en CPU, en GPUs integradas y en cualquier GPU dedicada (GTX 1060, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en todas las gamas actuales; incluso en CPU la inferencia es viable para lotes pequenos.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `hf_hub_download`), exportacion a TorchScript u ONNX no documentada pero factible; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| technion-replearn/hw1-checkpoints | no declarado (ResNet-18 ~11,2 M) | 3×32×32 | Vision (clasificacion, SSL, AE) | no disponible | Hugging Face |
| ResNet-18 preentrenado en ImageNet (torchvision) | ~11,2 M | 3×224×224 | Clasificacion visual | BSD-3-Clause (torchvision) | torchvision |
| SimCLR oficial (TPU, ResNet-50) | ~23,5 M | 3×224×224 | SSL contrastivo | Apache-2.0 (referencia) | repositorio Google |
| Modelos CIFAR-10 de referencia en papers | variable | 3×32×32 | Clasificacion CIFAR-10 | variable | variable |

La comparativa es orientativa: el repositorio no publica metricas propias, por lo que no es posible contrastar rendimiento numerico con las alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta instrucciones ni conversacion.
- Dominio muy restringido: entrenado exclusivamente en CIFAR-10; no se espera buena generalizacion fuera de imagenes de 32×32 con estadisticas similares.
- Licencia no declarada: no hay autorizacion explicita de uso comercial; conviene contactar con el autor antes de reutilizarlo en produccion.
- Sin metricas publicadas: no se puede afirmar su calidad relativa frente a otros encoders sin evaluarlo.
- Dependencia de la normalizacion: los pesos esperan entradas normalizadas con las medias y desviaciones de CIFAR-10; usarlas sin normalizar degrada la salida.
- Carga con `weights_only=False`: el codigo de la model card desactiva el modo seguro de `torch.load`, lo que implica riesgo si los archivos no son de confianza.
- Riesgo de sobreajuste en los checkpoints con 1 % de etiquetas; su uso como baseline debe acompanarse de validacion independiente.
- No hay informacion sobre sesgos, composicion del dataset mas alla de CIFAR-10, ni limitaciones eticas documentadas por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/technion-replearn/hw1-checkpoints
- CIFAR-10 (dataset): https://www.cs.toronto.edu/~kriz/cifar.html
- ResNet-18 en torchvision: https://pytorch.org/vision/stable/models/generated/torchvision.models.resnet18.html
- SimCLR (paper de referencia): https://arxiv.org/abs/2002.05709
- Documentacion de `huggingface_hub`: https://huggingface.co/docs/huggingface_hub
