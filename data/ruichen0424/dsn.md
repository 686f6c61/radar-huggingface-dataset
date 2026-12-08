# Ruichen0424/DSN

## Resumen

DSN (Dormant Spiking Neuron) no es un modelo de lenguaje al uso, sino un mecanismo de eficiencia energética para redes neuronales de impulsos (spiking neural networks, SNN) presentado en NeurIPS 2026 por Ruichen Ma, Yicai Chen, Pujun Zhou, Yue Zuo, Chongyang Li, Shuang Liu, Shaogang Hu y Guanchao Qiao. El repositorio de Hugging Face (Ruichen0424/DSN) contiene la implementación en PyTorch del método, no pesos preentrenados de un modelo conversacional; el tag "dummy" y el tamaño de 0,3 GB del repo apuntan a artefactos de código y assets de la publicación.

El problema que aborda es una fuente de coste computacional crónicamente ignorada en las SNN: además de la dispersión provocada por los impulsos de entrada (presinápticos), hasta un 44 % de las neuronas de un ResNet-18 entrenado en ImageNet permanecen en un estado profundamente inhibido, con potencial de membrana por debajo del umbral de disparo, y aun así consumen cómputo. DSN introduce una compuerta dinámica guiada por estado que permite a la neurona entrar en estado durmiente cuando su potencial cae por debajo de un umbral negativo, de modo que se omiten las operaciones postsinápticas redundantes para el resto de la muestra.

La relevancia del trabajo está en que la dormancia es ortogonal a la dispersión dirigida por entrada, por lo que puede combinarse con técnicas existentes, y en que se integra directamente en la dinámica neuronal y se entrena de extremo a extremo mediante retropropagación en el tiempo (BPTT) con gradientes subrogados. Los resultados reportados incluyen reducciones de energía estimada de entre el 40 % y más del 70 % en configuraciones con ResNet y Spike-Driven Transformer, sobre datasets estáticos y neuromórficos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SNN con compuerta de estado durmiente (DSN) sobre ResNet y Spike-Driven Transformer; no es un transformer de lenguaje |
| Parametros totales | no disponible (depende de la arquitectura base: ResNet-18, ResNet-34, SD-Transformer-2-256/512) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | no disponible; el repositorio contiene código PyTorch (no se documentan pesos publicados en safetensors ni GGUF) |

## Arquitectura y entrenamiento

DSN se apoya en la dinámica clásica de neurona de integración y disparo (LIF): el potencial de membrana acumula entradas y se reinicia al disparar. La innovación es una compuerta dirigida por estado que activa el modo durmiente cuando el potencial cae por debajo de un umbral negativo predefinido; durante ese estado, las operaciones postsinápticas asociadas a la neurona se omiten para el resto de la muestra de entrada. El mecanismo se integra en la propia dinámica neuronal y se entrena de extremo a extremo con BPTT y gradientes subrogados, de modo que la red aprende una política de dormancia que preserva el flujo de información crítico.

El trabajo evalúa dos paradigmas de aplicación: dormancia como optimización en tiempo de inferencia (ITO) aplicada a una SNN preentrenada, y entrenamiento DSN de extremo a extremo (DSN-BPTT). Las arquitecturas evaluadas incluyen ResNet-18 y ResNet-34, y Spike-Driven Transformer con 2 bloques y dimensión 256 o 512, sobre datasets estáticos (CIFAR-10, CIFAR-100, ImageNet) y neuromórficos (DVS-Gesture, DVS-CIFAR10), con 4 o 16 pasos temporales. El entorno de referencia es Python 3.10, PyTorch 2.8.0 y SpikingJelly 0.0.0.0.15.

## Capacidades

- Clasificación de imágenes estáticas (CIFAR-10, CIFAR-100, ImageNet) sobre arquitecturas SNN con ResNet.
- Clasificación de datos neuromórficos basados en eventos (DVS-Gesture, DVS-CIFAR10) con Spike-Driven Transformer.
- Reducción de cómputo postsináptico mediante omisión selectiva de neuronas en estado durmiente, con ahorros de energía estimada del 40 % al 70 % o más.
- Aplicación como optimización post-hoc (ITO) sobre SNN preentrenadas sin reentrenamiento.
- Entrenamiento de extremo a extremo con BPTT y gradientes subrogados para aprender la política de dormancia.
- Compatibilidad con la dispersión dirigida por entrada, al ser un mecanismo ortogonal.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en neuromórfica: servir de base para reproducir los experimentos del paper sobre CIFAR-10, CIFAR-100, ImageNet, DVS-Gesture y DVS-CIFAR10 usando el código del repositorio y SpikingJelly.
- Despliegue en hardware neuromórfico de bajo consumo: la omisión de cómputo postsináptico en neuronas inhibidas encaja con aceleradores event-driven donde el coste energético domina el diseño, con ahorros estimados de hasta el 73 % en ImageNet con ResNet-18.
- Optimización de SNN ya entrenadas en producción: aplicar DSN en modo ITO sobre un modelo existente para reducir energía de inferencia sin reentrenar, útil cuando el coste de reentrenamiento no es asumible.
- Visión embebida de bajo presupuesto energético: clasificación de imágenes o eventos en dispositivos con restricciones estrictas de vatios, donde la precisión puede sacrificarse marginalmente (por ejemplo, 95,64 % a 95,34 % en CIFAR-10 con ResNet-18) a cambio de la mitad de energía estimada.
- Procesamiento de sensores de eventos: aplicaciones con cámaras DVS en robótica o automoción que se beneficien de la reducción de cómputo en datos neuromórficos (DVS-Gesture, DVS-CIFAR10).
- Línea de investigación en eficiencia de redes: usar DSN como componente ortogonal a técnicas de pruning estático y dispersión por entrada para estudios comparativos de eficiencia, dado que el paper reporta superar a pruning estático en ImageNet con coste comparable.
- Formación y docencia: el repositorio sirve como implementación de referencia de dinámicas LIF con compuertas de estado entrenables para cursos de redes neuromórficas.

## Benchmarks y rendimiento

Resultados DSN-BPTT reportados en el paper (energía estimada por inferencia, comparada con la SNN base correspondiente):

| Dataset | Arquitectura | Pasos | Precision base (%) | Precision DSN (%) | Energia base / DSN (mJ) |
|---|---|---|---|---|---|
| CIFAR10 | ResNet-18 | 4 | 95,64 | 95,34 | 0,28 / 0,14 |
| CIFAR100 | ResNet-18 | 4 | 77,32 | 76,85 | 0,30 / 0,16 |
| CIFAR100 | SD-Transformer-2-512 | 4 | 78,40 | 79,36 | 0,58 / 0,33 |
| DVS-Gesture | SD-Transformer-2-256 | 16 | 96,88 | 96,88 | 1,82 / 1,05 |
| DVS-CIFAR10 | SD-Transformer-2-256 | 16 | 78,1 | 77,9 | 1,51 / 0,72 |
| ImageNet | ResNet-18 | 4 | 63,10 | 64,44 | 4,29 / 1,17 |
| ImageNet | ResNet-34 | 4 | 69,42 | 69,63 | 5,11 / 1,83 |

En ImageNet con ResNet-18, DSN-BPTT alcanza 64,44 % de precisión con una reducción de energía estimada del 73 % respecto a la base, y el paper afirma mejorar la precisión de la SNN base en 1,34 puntos y superar a técnicas de pruning estático de referencia con costes comparables.

## Requisitos de hardware

- No se publican requisitos de VRAM ni pesos preentrenados; el repositorio contiene código de entrenamiento e inferencia, no un checkpoint listo para desplegar.
- El entrenamiento DSN-BPTT requiere GPU con soporte CUDA para PyTorch 2.8.0; el paper no especifica el hardware utilizado en los experimentos.
- Para reproducir ImageNet con ResNet-18 o ResNet-34 se recomienda al menos una GPU de 24 GB (RTX 3090/4090, A5000) o superior (A100, H100) según el tamaño de lote y los pasos temporales; no es un dato confirmado por el paper.
- Las configuraciones CIFAR y DVS con ResNet-18 o SD-Transformer-2-256 son viables en GPU de consumo de 8-16 GB, aunque no se documentan cifras exactas.
- Opciones de despliegue: el código es PyTorch nativo con SpikingJelly; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La energía se reporta en milijulios estimados por inferencia, no en latencia de reloj.

## Comparativa con modelos similares

No disponible. El paper compara con pruning estático de referencia y con la SNN base correspondiente, pero la información proporcionada no incluye nombres, parámetros ni resultados detallados de esos métodos alternativos, ni de otras SNN comparables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso. Cualquier uso conversacional es inadecuado.
- El repositorio no publica pesos preentrenados ni pipeline de Hugging Face; es código de investigación para reproducir experimentos.
- El tag "dummy" en Hugging Face sugiere que el repo se usa como artefacto de publicación, no como modelo desplegable.
- Los ahorros de energía son estimaciones analíticas (milijulios por inferencia), no mediciones en hardware neuromórfico real; la traslación a vatios reales depende de la plataforma.
- En varias configuraciones la precisión baja ligeramente respecto a la base (CIFAR-10: -0,30 puntos; CIFAR-100 ResNet-18: -0,47; DVS-CIFAR10: -0,20), lo que exige evaluar el compromiso precisión-energía por caso.
- El umbral negativo que activa la dormancia es un hiperparámetro; un valor mal ajustado puede degradar la precisión o anular el ahorro.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática porque el modelo no procesa lenguaje; los sesgos relevantes serían los de los datasets de visión empleados, no analizados en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero el paper y los resultados deben citarse según el BibTeX incluido.
- Dependencia de versiones concretas (PyTorch 2.8.0, SpikingJelly 0.0.0.0.15, Python 3.10); incompatibilidades con versiones más recientes pueden requerir ajustes.

## Enlaces

- Hugging Face: https://huggingface.co/Ruichen0424/DSN
- Paper (arXiv): https://arxiv.org/abs/2610.21748
- Página NeurIPS 2026: https://neurips.cc/virtual/2026/loc/sydney/poster/150735
- Repositorio GitHub: https://github.com/Ruichen0424/DSN
