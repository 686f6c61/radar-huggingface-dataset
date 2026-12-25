# Vieeeen/otflow-shap-cifar10-1rf-100k

## Resumen

OTFlow-SHAP CIFAR-10 es un checkpoint de un modelo de generación de imágenes incondicional basado en Rectified Flow (1-RF) con arquitectura NCSN++ (un campo de velocidad de tipo U-Net con bloques de atención), entrenado sobre el conjunto de entrenamiento de CIFAR-10 (50.000 imágenes de 32 × 32 píxeles). Lo publica el usuario Vieeeen en Hugging Face como material de reproducibilidad del artículo "From Baselines to Transport Geodesics: Axiomatic Attribution via Optimal Generative Flows" (arXiv:2603.05093), que propone OTFlow-SHAP, un método de atribución explicable que sustituye las trayectorias de interpolación de Integrated Gradients por geodésicas de transporte óptimo definidas por flujos generativos.

El repositorio no contiene únicamente el generador: incluye también un clasificador ResNet-18 preentrenado en CIFAR-10 (de Eduardo Dadalto, sin reentrenar) para que se pueda ejecutar el pipeline completo de explicabilidad. El flujo se reentrenó desde cero en cuatro NVIDIA GH200 tras perderse los pesos originales del artículo, y se detuvo en 100.000 pasos de los 300.000 previstos, por lo que el checkpoint lleva la marca `complete=False`; los pesos EMA (decaimiento 0,9999) son los destinados a inferencia.

Su relevancia es acotada pero clara: es una pieza de infraestructura de investigación para estudiar atribución axiomática en modelos generativos, no un modelo de propósito general. Su repo ocupa 0,3 GB y la licencia es MIT, con la salvedad de que los ficheros fuente del NCSN++ conservan atribución a Google Research y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NCSN++ (campo de velocidad de tipo U-Net con bloques de atención) para Rectified Flow 1-RF; clasificador auxiliar ResNet-18 |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imágenes, no de texto) |
| Tipos de cuantización | No disponible; el checkpoint se distribuye en precisión completa de PyTorch (`.pth` / `.bin`), sin versiones cuantizadas publicadas |
| Idiomas soportados | No aplica (generación de imágenes sin condicionamiento textual) |
| Licencia | MIT para el repositorio y el ResNet-18 incluido; Apache 2.0 para los ficheros fuente del NCSN++ |
| Formato de pesos | PyTorch: `ema_100000.pth` (flujo) y `classifier/pytorch_model.bin` (clasificador); `model_config.json` con arquitectura, preprocesado y hashes |

## Arquitectura y entrenamiento

El generador es un campo de velocidad NCSN++ que define un Rectified Flow de una sola rectificación (1-RF): el modelo aprende a predecir la velocidad de una trayectoria casi recta entre ruido gaussiano y datos, de modo que la generación se obtiene integrando esa EDO. La arquitectura NCSN++ es una U-Net con bloques de atención y escalas de ruido, adaptada aquí a 32 × 32 píxeles. El checkpoint liberado corresponde a los pesos EMA tras 100.000 pasos de entrenamiento (de 300.000 planificados), con tamaño de lote global de 512 (128 por GPU) sobre las 50.000 imágenes del split de entrenamiento de CIFAR-10, con decaimiento EMA de 0,9999. El entrenamiento se llevó a cabo en cuatro NVIDIA GH200 porque los pesos originales de los experimentos del artículo (realizados en una RTX 3090) se perdieron.

El clasificador acompañante es un ResNet-18 de Eduardo Dadalto preentrenado en CIFAR-10, incluido sin modificaciones ni ajuste fino. La parte de explicabilidad (OTFlow-SHAP) no vive en los pesos: es un explicador separado que reutiliza el flujo para construir trayectorias geodésicas de transporte óptimo entre la imagen y una referencia, y agrega gradientes a lo largo de ellas. El repositorio advierte explícitamente de que este release no contiene los checkpoints ni los resultados experimentales originales del artículo.

## Capacidades

- Generación incondicional de imágenes de 32 × 32 píxeles en el dominio CIFAR-10 (10 clases: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión).
- Muestreo por integración de la EDO del campo de velocidad con pasos configurables (el número de pasos no se especifica en la información disponible).
- Clasificación de imágenes CIFAR-10 de 32 × 32 mediante el ResNet-18 incluido.
- Soporte para atribución explicable con OTFlow-SHAP y con Integrated Gradients estándar, siempre que se use el código del repositorio de GitHub asociado.
- No soporta condicionamiento textual, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento ni de otras modalidades (audio, vídeo, texto).

## Casos de uso

- Investigación en atribución axiomática: usar el flujo y el clasificador incluidos para reproducir las métricas de deletion AUC de OTFlow-SHAP frente a Integrated Gradients estándar sobre el subconjunto de 482 imágenes del split de test (semilla 42, probabilidad predicha > 0,8), tal como documenta la model card.
- Evaluación comparativa de métodos de explicabilidad: emplear el pipeline como banco de pruebas para medir protocolos de deletion Zero y Blur, con métricas de logit y de probabilidad, y comparar variantes de explicadores sin reentrenar el clasificador.
- Docencia y divulgación sobre flujos generativos: el tamaño reducido (0,3 GB) y la resolución de 32 × 32 permiten ilustrar en clase cómo se integra un campo de velocidad NCSN++ y cómo se construyen geodésicas de transporte óptimo entre distribuciones.
- Desarrollo de explicadores sobre otros dominios: el propio repositorio indica que el explicador es reutilizable; se puede emparejar con un clasificador propio y con un Rectified Flow u OTFlow entrenado en el conjunto objetivo (por ejemplo, imágenes médicas o industriales de baja resolución) sin tocar el código del explicador.
- Validación de infraestructura de entrenamiento de flujos: el checkpoint sirve como referencia de convergencia parcial (100.000 pasos, EMA 0,9999) para calibrar curvas de pérdida y calidad de muestreo en configuraciones multi-GPU.
- Auditoría de clasificadores en dominios de bajo riesgo: generar mapas de atribución sobre el ResNet-18 de CIFAR-10 para estudiar sistemáticamente los 14 casos mal clasificados del subconjunto documentado y analizar qué regiones de la imagen empujan la predicción errónea.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de deletion AUC del subconjunto de 482 imágenes de test de CIFAR-10 (semilla 42, probabilidad predicha > 0,8, incluyendo 14 mal clasificadas). Se reporta media ± desviación estándar muestral; menor es mejor.

Protocolo de deletion de logit (protocolo del artículo):

| Método | Deletion Zero ↓ | Deletion Blur ↓ |
|---|---:|---:|
| Integrated Gradients estándar | 1,1383 ± 2,0219 | 3,9792 ± 2,8823 |
| OTFlow-SHAP | 0,9091 ± 1,9255 | 2,5988 ± 3,2074 |

Protocolo de deletion de probabilidad:

| Método | Deletion Zero ↓ | Deletion Blur ↓ |
|---|---:|---:|
| Integrated Gradients estándar | 0,1749 ± 0,1924 | 0,4226 ± 0,2749 |
| OTFlow-SHAP | 0,1609 ± 0,1788 | 0,3031 ± 0,2943 |

Según la model card, OTFlow-SHAP obtiene una AUC media inferior a Integrated Gradients estándar en las cuatro combinaciones (Zero y Blur, con logit y con probabilidad) sobre este subconjunto. No se publican FID, IS u otras métricas de calidad de generación en la información disponible, ni resultados de benchmarks de texto como MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con un repositorio de 0,3 GB que contiene flujo y clasificador, el checkpoint en precisión de 32 bits cabe holgadamente en GPUs de consumo; la memoria de activación durante la integración de la EDO depende del número de pasos y del tamaño de lote, parámetros no documentados.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA compatible con PyTorch; el entrenamiento se realizó en cuatro NVIDIA GH200 y los experimentos originales en una NVIDIA GeForce RTX 3090, lo que indica que una RTX 3090 es suficiente para tareas de entrenamiento e inferencia de este modelo.
- GPU de consumo: sí, cabe en tarjetas de gama media y alta (RTX 3060 en adelante) por el tamaño del checkpoint, aunque no hay medidas de VRAM publicadas.
- Opciones de despliegue: código PyTorch propio del repositorio https://github.com/cenweizhang/OTFlowSHAP; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de difusión/flujo.
- Latencia y throughput: no disponibles; no se publican tiempos de muestreo ni de explicación.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / resolución | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OTFlow-SHAP CIFAR-10 (este release) | Rectified Flow 1-RF, NCSN++ + ResNet-18 clasificador | 0,3 GB, 32 × 32, CIFAR-10 | MIT (repo y ResNet-18), Apache 2.0 (fuentes NCSN++) | Hugging Face, código en GitHub | Checkpoint parcial (100.000/300.000 pasos) |
| Checkpoints originales del artículo (arXiv:2603.05093) | Rectified Flow sobre CIFAR-10 | No disponible | No disponible | No disponibles (pesos perdidos) | Sustituidos por el reentrenamiento en GH200 |
| ResNet-18 de Eduardo Dadalto para CIFAR-10 | Clasificador convolucional | ResNet-18 estándar, CIFAR-10 | MIT | Hugging Face (`edadaltocg/resnet18_cifar10`) | Es exactamente el clasificador incluido aquí, sin cambios |
| Flujos Rectified / Diffusion para CIFAR-10 en general | NCSN++, EDM, DDPM, Rectified Flow | Decenas de millones de parámetros, 32 × 32 | Variable (MIT, Apache 2.0, CC-BY) | Múltiples repositorios | No se dispone de cifras concretas de un modelo comparable en la información proporcionada |

No hay en la información disponible una comparativa numérica contra otros flujos rectificados de CIFAR-10, por lo que cualquier contraste de calidad de generación (FID, IS) queda fuera del alcance de esta ficha.

## Limitaciones y advertencias

- El checkpoint está inacabado: 100.000 pasos de 300.000 planificados, con la marca `complete=False`; la calidad de muestreo y la fidelidad del flujo no alcanzan la del entrenamiento completo.
- No es el checkpoint original del artículo: los pesos de los experimentos publicados se perdieron y este es un reentrenamiento posterior, por lo que los resultados pueden no coincidir con los reportados en arXiv:2603.05093.
- Los datos de benchmark proceden de un único subconjunto de 482 imágenes del test set con umbral de confianza > 0,8; las desviaciones estándar son grandes (por ejemplo, 2,5988 ± 3,2074 en Deletion Blur con logit) y las conclusiones sobre una ventaja sistemática de OTFlow-SHAP no están respaldadas con otros conjuntos.
- Dominio muy restringido: solo genera y clasifica imágenes de 32 × 32 de CIFAR-10; no es un modelo de imágenes en general ni de texto, y no se ha evaluado su transferencia a otros dominios.
- El clasificador incluido se tomó de terceros sin ajuste fino; los sesgos y errores del ResNet-18 (incluidas las 14 imágenes mal clasificadas del subconjunto documentado) se trasladan directamente a los mapas de atribución.
- Riesgo de alucinación no aplica en el sentido textual, pero la generación de imágenes fuera de la distribución de CIFAR-10 puede producir muestras sin sentido o artefactos no caracterizados.
- Licencias mixtas: el repo es MIT, el ResNet-18 es MIT y los ficheros fuente del NCSN++ conservan atribución a Google Research y Apache 2.0; hay que respetar ambas condiciones en productos derivados.
- No hay soporte multilingüe ni de texto condicional, por lo que no puede integrarse en flujos de trabajo que requieran prompts en lenguaje natural.
- Cualquier uso en producción que dependa de las estimaciones de VRAM, latencia o throughput debe medirse en el hardware objetivo, ya que no se ofrecen cifras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vieeeen/otflow-shap-cifar10-1rf-100k
- Artículo (página del paper en HF): https://huggingface.co/papers/2603.05093
- Código en GitHub: https://github.com/cenweizhang/OTFlowSHAP
- Clasificador ResNet-18 de origen: https://huggingface.co/edadaltocg/resnet18_cifar10/tree/ccacbae365101b9bfa45e1f17f4acac30c2601b2
- Checkpoint del flujo: `ema_100000.pth` (raíz del repositorio)
- Clasificador incluido: `classifier/pytorch_model.bin`
- Configuración: `model_config.json`
- Licencias incluidas: `classifier/LICENSE-MIT`, `rf_model/LICENSE-APACHE`
