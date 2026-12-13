# NeuralCodecs/nemo-nano-codec-22khz-1.78kbps-12.5fps-ONNX

## Resumen

NeMo Nano Codec (22 kHz, 1,78 kbps, 12,5 fps) en formato ONNX es una conversión del códec neuronal de audio desarrollado por NVIDIA, publicada por el usuario NeuralCodecs. Se trata de un códec neuronal de bajísimo bitrate que comprime audio monofónico a 22.050 Hz en tokens discretos mediante cuantización vectorial, y reconstruye la señal a partir de esos tokens. El modelo original forma parte de la familia NeMo y está descrito en el artículo arXiv:2508.05835.

La relevancia de este códec reside en su ratio de compresión: 1,78 kbps con 12,5 fotogramas por segundo (1764 muestras por fotograma) lo sitúan en el régimen de los códecs neuronales de muy bajo bitrate, útiles para transmisión de voz, tokenización de audio para modelos de lenguaje y almacenamiento eficiente. La versión ONNX permite ejecutar el codificador y el decodificador con onnxruntime sin dependencia del stack completo de NeMo, lo que facilita su integración en pipelines de producción en Python, C++ o entornos edge.

Esta ficha describe la variante ONNX; el modelo base es `nvidia/nemo-nano-codec-22khz-1.78kbps-12.5fps`. La model card no proporciona detalles sobre número de parámetros, composición del dataset de entrenamiento ni resultados de benchmarks, por lo que esos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neuronal encoder-decoder con cuantización vectorial (vector quantization) en dos etapas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa audio en fotogramas de 1764 muestras (12,5 fps) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos ONNX; no se documentan variantes de cuantización) |
| Idiomas soportados | no disponible (el códec es agnóstico al idioma; procesa señal de audio) |
| Licencia | Dual: pesos originales bajo NVIDIA Open Model License; modificaciones bajo Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx y decoder.onnx) |
| Frecuencia de muestreo | 22.050 Hz, mono |
| Bitrate | 1,78 kbps |
| Tasa de fotogramas | 12,5 fps (1764 muestras por fotograma) |
| Tamano del repo | 0,3 GB |
| Pipeline | feature-extraction (audio-to-audio) |

## Arquitectura y entrenamiento

El códec emplea una arquitectura de dos etapas: un codificador que comprime la forma de onda de audio en tokens discretos mediante cuantización vectorial, y un decodificador que reconstruye la señal a partir de esos tokens. Según el título del artículo asociado (arXiv:2508.05835), el modelo original utiliza *finite scalar quantization* (FSQ) y entrenamiento basado en modelos de lenguaje. La versión ONNX expone dos grafos separados, `encoder.onnx` y `decoder.onnx`, con entradas y salidas documentadas en la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino supervisado. Tampoco se detalla la arquitectura interna de las etapas (capas convolucionales, transformers, etc.) más allá de la descripción general encoder-decoder con VQ. La innovación principal documentada es el uso de FSQ combinado con entrenamiento tipo LM para lograr un bitrate muy bajo manteniendo calidad de reconstrucción.

## Capacidades

- Compresión de audio monofónico a 22.050 Hz en tokens discretos a 1,78 kbps.
- Reconstrucción de audio a partir de tokens (audio-to-audio).
- Tokenización de audio apta para alimentar modelos de lenguaje o pipelines de modelado discreto.
- Extracción de características de audio (pipeline feature-extraction).
- Ejecución con onnxruntime, sin necesidad del stack NeMo.
- Procesamiento por fotogramas de 1764 muestras, con relleno (padding) requerido para audio de longitud no múltipla del fotograma.
- No soporta tool calling, agentes, visión ni audio-texto; es exclusivamente un códec de audio.

## Casos de uso

- Transmisión de voz de bajo ancho de banda: a 1,78 kbps el códec permite enviar audio por canales muy limitados (radio, satélite, IoT) manteniendo inteligibilidad, gracias a su tasa de 12,5 fps y su ventana de fotograma fija.
- Tokenización de audio para modelos de lenguaje: los tokens discretos pueden alimentar LLMs multimodales o modelos de predicción de tokens de audio en pipelines de generación y comprensión.
- Almacenamiento eficiente de archivos de voz: la compresión extrema reduce el espacio de archivos de llamadas, grabaciones o datasets de voz respecto a códecs clásicos.
- Preprocesado en pipelines de ASR: el códec puede actuar como extractor de características compactas antes de un modelo de reconocimiento de voz.
- Integración en aplicaciones edge: al distribuirse en ONNX y ejecutarse con onnxruntime, puede desplegarse en dispositivos con recursos limitados sin GPU dedicada.
- Investigación en códecs neuronales: sirve como referencia reproducible para comparar FSQ frente a otras técnicas de cuantización en tareas de compresión de audio.
- Prototipado rápido en Python: el ejemplo de la model card permite montar un pipeline completo de codificación y decodificación con pocas líneas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo (0,3 GB) sugiere un modelo ligero que probablemente quepa en memoria de CPU y en GPUs de gama baja, pero no se documentan cifras exactas.
- GPU recomendadas: no disponible; al ejecutarse con onnxruntime puede funcionar en CPU y en GPUs consumer, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repo, pero no confirmado en la documentación.
- Opciones de despliegue: onnxruntime (documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un códec de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Bitrate | Frecuencia | Licencia | Formato |
|---|---|---|---|---|---|
| NeMo Nano Codec 22kHz (este) | Códec neuronal VQ/FSQ | 1,78 kbps | 22.050 Hz | NVIDIA Open Model License / Apache 2.0 | ONNX |
| Modelo base nvidia/nemo-nano-codec-22khz-1.78kbps-12.5fps | Códec neuronal VQ/FSQ | 1,78 kbps | 22.050 Hz | NVIDIA Open Model License | NeMo (pesos originales) |
| Otros códecs neuronales de bajo bitrate | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa audio monofónico a 22.050 Hz; no admite estéreo ni otras frecuencias sin remuestreo previo.
- Requiere rellenar el audio a múltiplos de 1764 muestras antes de codificar; el audio no múltiplo debe recortarse tras la decodificación.
- El bitrate de 1,78 kbps implica una compresión muy agresiva, con posible pérdida de calidad en señales complejas (música, ruido, habla solapada).
- No se documentan sesgos ni evaluación de calidad subjetiva (MOS) en la información disponible.
- Riesgo de artefactos de reconstrucción en audio fuera de distribución del entrenamiento.
- Licencia dual: los pesos originales están sujetos a la NVIDIA Open Model License, que prohíbe usos como vigilancia ilegal, recogida de datos biométricos sin consentimiento y acoso; las modificaciones se licencian bajo Apache 2.0. Es necesario revisar la licencia NVIDIA para uso comercial.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- No se especifican requisitos de hardware ni latencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/NeuralCodecs/nemo-nano-codec-22khz-1.78kbps-12.5fps-ONNX
- Modelo base: https://huggingface.co/nvidia/nemo-nano-codec-22khz-1.78kbps-12.5fps
- Artículo: https://arxiv.org/abs/2508.05835v1
- Repositorio NeMo: https://github.com/NVIDIA-NeMo/NeMo
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
