# ThinothW/DFDS-EfficientNet-B2-Deepfake-Detection-Engine

## Resumen

DFDS-XAI EfficientNet-B2 Deepfake Detection Engine es un modelo de clasificación de imágenes desarrollado por ThinothW (usuario individual, no un laboratorio corporativo) orientado a la detección de deepfakes en pipelines de verificación de identidad FinTech (KYC). Se basa en un backbone EfficientNet-B2 preentrenado en ImageNet, al que se le añade una cabeza de clasificación personalizada (dropout p=0.3 y una capa lineal de 1408 a 2 nodos) para discriminar entre imágenes reales y manipuladas. El modelo se distribuye como pesos de inferencia en formato `pytorch_model.bin` junto con un script `inference.py` que integra detección y recorte facial mediante RetinaFace.

La propuesta del autor es un enfoque de transfer learning en dos fases con un protocolo estricto de aislamiento de identidades entre los conjuntos de entrenamiento y test, lo que evita fugas de datos. El modelo reporta un 96,00% de accuracy y un ROC-AUC de 0,9930 en el conjunto de test in-domain (21.316 imágenes), y un rendimiento más modesto en evaluación zero-shot sobre el benchmark DF40 (67,95% de accuracy pooled, 0,7150 ROC-AUC). Es relevante para desarrolladores que necesiten un detector ligero, desplegable en CPU o GPU de consumo, para tareas de anti-spoofing y verificación biométrica, aunque con limitaciones claras de generalización fuera de su distribución de entrenamiento.

El repositorio es pequeño (0,1 GB), con licencia Apache 2.0, y está etiquetado exclusivamente en inglés. A fecha de la información disponible no registra descargas y cuenta con 2 likes, lo que indica que es un proyecto reciente y de baja adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN, EfficientNet-B2 (backbone preentrenado en ImageNet) con cabeza lineal personalizada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 260x260 RGB) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en `pytorch_model.bin`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | apache-2.0 |
| Formato de pesos | `pytorch_model.bin` (PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea un backbone EfficientNet-B2 preentrenado en ImageNet, con una resolución de entrada de 260x260 píxeles RGB normalizada con la media y desviación estándar de ImageNet. Sobre el backbone se añade una cabeza personalizada compuesta por dropout con p=0,3 y una capa lineal que proyecta las 1408 características del backbone a 2 nodos (real/fake). La función de pérdida es CrossEntropyLoss y el optimizador AdamW. El pipeline de inferencia incluye detección y recorte facial con RetinaFace antes de la clasificación, lo que estandariza la entrada y elimina variabilidad de encuadre.

El entrenamiento sigue un esquema de transfer learning en dos fases sobre el dataset `ThinothW/Deepfake-Identity-Isolated-Dataset-PreP`, con un protocolo de aislamiento de identidades para evitar fugas entre train y test. Los detalles sobre número de tokens o composición exacta del dataset no están disponibles en la información proporcionada. El checkpoint reportado corresponde al Epoch 19 de la fase 2, con una validation loss de 0,1344. No se documenta el uso de RLHF/DPO (no aplica a un clasificador de visión) ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación binaria de imágenes faciales en real o fake (deepfake).
- Detección y recorte facial automático mediante RetinaFace integrado en el script de inferencia.
- Selección automática de dispositivo (CUDA, Apple MPS o CPU).
- Normalización de tensores con estadísticas de ImageNet incluida en el pipeline.
- Detección de manipulaciones de tipo Face Swap y Entire Face Synthesis (EFS), con mejor rendimiento en familias generativas de difusión.
- Capacidad de generalización zero-shot limitada a familias generativas vistas durante el entrenamiento (difusión tipo MidJourney o CollabDiff).
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni generación de texto.
- No soporta visión general más allá de la clasificación facial binaria.
- Capacidades multilingües: no aplica (modelo de visión; etiqueta de idioma en).

## Casos de uso

- Verificación de identidad en onboarding KYC: el modelo puede clasificar capturas de documento o selfies como reales o manipuladas antes de pasarlas a un sistema biométrico, aprovechando su 96% de accuracy in-domain y su pipeline de recorte facial con RetinaFace.
- Anti-spoofing en autenticación biométrica: integrado como filtro previo en un flujo de reconocimiento facial, detecta intentos de suplantación mediante Face Swap en tiempo de login.
- Moderación de contenido en plataformas: clasificación por lotes de imágenes de perfil subidas por usuarios para marcar posibles deepfakes antes de publicación.
- Análisis forense de imágenes sospechosas: uso como primera pasada en un pipeline de investigación para priorizar imágenes que requieren análisis humano o herramientas más pesadas.
- Detección de contenido sintético en medios: filtrado de imágenes generadas por difusión (MidJourney, CollabDiff) en flujos de verificación de noticias o redes sociales, donde el modelo mantiene 83-93% de accuracy.
- Pruebas de robustez de sistemas biométricos: uso del modelo como baseline para evaluar la resistencia de un sistema KYC frente a distintos métodos de manipulación.
- Despliegue en entornos con recursos limitados: al ser un EfficientNet-B2 con pesos de ~0,1 GB, puede ejecutarse en CPU o en GPUs de consumo, adecuado para prototipos o entornos edge.

## Benchmarks y rendimiento

Evaluación in-domain (21.316 imágenes aisladas por identidad):

| Scope | Accuracy | ROC-AUC | Precision | Recall | F1 | Support |
|---|---|---|---|---|---|---|
| Fake (0) | N/A | N/A | 0,9563 | 0,9644 | 0,9603 | 10.706 |
| Real (1) | N/A | N/A | 0,9638 | 0,9555 | 0,9597 | 10.610 |
| Overall (macro) | 96,00% | 99,30% | 0,9601 | 0,9600 | 0,9600 | 21.316 |

Evaluación cross-dataset zero-shot sobre DF40 (6.216 imágenes, 8 métodos):

| Scope | Accuracy | ROC-AUC | Precision | Recall | F1 | Support |
|---|---|---|---|---|---|---|
| Fake (0) | N/A | N/A | 0,8345 | 0,4479 | 0,5829 | 3.108 |
| Real (1) | N/A | N/A | 0,6227 | 0,9112 | 0,7398 | 3.108 |
| Pooled (macro) | 67,95% | 71,50% (75,68% ponderado) | 0,7286 | 0,6795 | 0,6614 | 6.216 |

Desglose por método generativo (zero-shot):

| Método | Tipo | N | Accuracy | F1 | ROC-AUC | Detección fake | Detección real |
|---|---|---|---|---|---|---|---|
| MidJourney | Difusión / EFS | 742 | 93,13% | 0,9266 | 0,9961 | 99,5% | 86,8% |
| CollabDiff | Difusión / EFS | 800 | 83,13% | 0,8525 | 0,9709 | 68,8% | 97,5% |
| StarGAN | GAN | 794 | 74,81% | 0,7831 | 0,8545 | 58,7% | 90,9% |
| HeyGen | Face Swap | 800 | 70,50% | 0,7526 | 0,8172 | 51,2% | 89,8% |
| DeepFaceLab | Face Swap | 702 | 69,37% | 0,6805 | 0,7692 | 73,5% | 65,2% |
| StarGAN-v2 | GAN | 800 | 52,75% | 0,6730 | 0,6200 | 8,2% | 97,2% |
| StyleClip | Latent Edit | 778 | 51,54% | 0,6696 | 0,5650 | 4,9% | 98,2% |
| whichfaceisreal | GAN | 800 | 50,00% | 0,6667 | 0,4759 | 0,0% | 100,0% |

Rendimiento agregado por vector de amenaza:

| Categoría | N | Accuracy | ROC-AUC ponderado |
|---|---|---|---|
| 8 métodos (media ponderada) | 6.216 | 67,95% | 0,7568 |
| EFS (MidJourney + CollabDiff) | 1.542 | 87,93% | 0,9830 |
| Face Swap (HeyGen + DFL) | 1.502 | 69,97% | 0,7948 |
| Total FinTech relevante (EFS + FS) | 3.044 | 79,07% | 0,8901 |
| GAN no vistas (familia StarGAN) | 3.172 | 57,28% | 0,6289 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un EfficientNet-B2 con entrada 260x260 y pesos de ~0,1 GB requiere típicamente menos de 1 GB de VRAM en FP32 para inferencia, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no especificadas; el pipeline soporta CUDA, Apple MPS y CPU.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (EfficientNet-B2), aunque no se detallan modelos concretos.
- Opciones de despliegue: script `inference.py` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador de visión).
- Latencia y throughput: no disponibles.
- Dependencias: `torch`, `torchvision`, `opencv-python`, `retina-face`, `pillow`; para TensorFlow 2.20+ con RetinaFace se requiere `export TF_USE_LEGACY_KERAS=1`.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la información disponible. Como referencia de categoría, los detectores de deepfake basados en EfficientNet (B0-B4) y los clasificadores de imágenes sintéticas tipo CNNDetection o UniversalFakeDetect son alternativas habituales, pero no se dispone de métricas comparativas verificadas en esta ficha. Se indica "no disponible" para evitar datos inventados.

## Limitaciones y advertencias

- Generalización limitada: el rendimiento cae del 96% in-domain al 67,95% en zero-shot sobre DF40; en métodos GAN no vistos (StarGAN-v2, StyleClip, whichfaceisreal) la accuracy ronda el 50%, lo que equivale a azar.
- Detección de fake baja en zero-shot: el recall para la clase fake es de 0,4479, lo que implica que más de la mitad de los deepfakes no vistos pueden pasar como reales.
- Sesgo hacia familias generativas de difusión: el modelo generaliza bien a MidJourney y CollabDiff (83-93%) pero mal a GAN y edición latente.
- Dependencia del recorte facial con RetinaFace: fallos en la detección facial pueden degradar la clasificación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos negativos y falsos positivos con confianza alta.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo no está auditado para producción crítica.
- Idiomas: solo etiquetado en inglés; no procesa texto.
- Adopción muy baja (0 descargas, 2 likes): no hay validación independiente de los resultados reportados.
- Fecha de creación futura (2026-06-11) en los metadatos: conviene verificar la vigencia y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ThinothW/DFDS-EfficientNet-B2-Deepfake-Detection-Engine
- Dataset de entrenamiento: https://huggingface.co/datasets/ThinothW/Deepfake-Identity-Isolated-Dataset-PreP
- Repositorio GitHub (arquitectura completa): https://github.com/thinothw/DFDS-XAI
- Benchmark DF40 (referenciado en la model card): no se proporciona enlace directo en la información disponible.
