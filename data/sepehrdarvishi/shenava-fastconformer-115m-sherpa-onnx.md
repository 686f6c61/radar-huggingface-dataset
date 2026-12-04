# sepehrdarvishi/shenava-fastconformer-115m-sherpa-onnx

## Resumen

Shenava FastConformer 115M Sherpa-ONNX es una conversión al formato ONNX del modelo de reconocimiento automático de voz (ASR) Shenava FastConformer 115M, desarrollado originalmente por Reza2kn / VisualEars. Esta versión, publicada por el usuario sepehrdarvishi, empaqueta el modelo en una build de sherpa-onnx con arquitectura RNNT (Recurrent Neural Network Transducer) y cuantización int8 aplicada a las operaciones MatMul, lo que reduce el peso y acelera la inferencia en CPU.

El modelo está especializado en transcripción de voz en persa (fa) y su tamaño de 115 millones de parámetros lo sitúa en la gama ligera, apta para despliegue en entornos con recursos limitados. La conversión a ONNX y la integración con sherpa-onnx permiten ejecutar el modelo sin necesidad de frameworks de deep learning pesados, facilitando su uso en aplicaciones de producción, dispositivos embebidos o pipelines de audio en tiempo real.

La relevancia de esta ficha radica en que se trata de una build de inferencia optimizada de un modelo ASR persa, un idioma con relativamente pocos recursos abiertos en comparación con el inglés. La licencia Apache 2.0 facilita su adopción comercial, aunque la información pública disponible es muy escasa y no se han publicado benchmarks ni detalles de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer RNNT (transducer) |
| Parametros totales | 115M (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 en operaciones MatMul |
| Idiomas soportados | persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (build sherpa-onnx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es FastConformer, una variante eficiente del modelo Conformer que combina capas de atención y convoluciones para capturar dependencias locales y globales en secuencias de audio. Sobre esta base se aplica un decodificador RNNT (Recurrent Neural Network Transducer), que permite transcripción en streaming sin necesidad de un modelo de lenguaje externo separado. El modelo original del que deriva esta build fue desarrollado por Reza2kn / VisualEars.

Esta versión concreta es una conversión a ONNX realizada por sepehrdarvishi, con cuantización int8 aplicada a las operaciones MatMul para reducir el tamaño y mejorar el rendimiento en CPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino supervisado. La model card no incluye detalles sobre el proceso de entrenamiento original.

## Capacidades

- Reconocimiento automático de voz (ASR) en persa.
- Transcripción de audio a texto con arquitectura RNNT, adecuada para streaming.
- Inferencia optimizada mediante sherpa-onnx, sin dependencias de PyTorch o TensorFlow.
- Cuantización int8 que reduce el uso de memoria y acelera la ejecución en CPU.
- No se ha documentado soporte de tool calling, agentes, visión, audio más allá de ASR, ni capacidades multilingües adicionales.
- No se ha documentado modo thinking ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y entrevistas en persa: el modelo puede convertir audio grabado en texto para actas o subtítulos, gracias a su tamaño ligero y su formato ONNX que permite ejecución en servidores sin GPU.
- Subtitulado automático de vídeo en persa: integrado en pipelines de procesamiento de audio, el modelo RNNT permite generar subtítulos con baja latencia en streaming.
- Asistentes de voz para atención al cliente en persa: la build sherpa-onnx facilita el despliegue en entornos de producción con CPU, permitiendo transcripción en tiempo real de llamadas.
- Aplicaciones móviles o embebidas de dictado en persa: el tamaño de 115M parámetros y la cuantización int8 hacen viable la inferencia en dispositivos con recursos limitados.
- Indexación y búsqueda de contenido audiovisual en persa: transcripción masiva de archivos de audio para alimentar motores de búsqueda o sistemas de recuperación de información.
- Investigación en ASR para lenguas de bajos recursos: el modelo sirve como base para experimentos de ajuste fino o evaluación de técnicas de cuantización en persa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoría de despliegues, ya que la build sherpa-onnx está pensada para CPU; en GPU, el modelo cuantizado a int8 ocuparía aproximadamente 0,2 GB o menos.
- GPU recomendadas: no disponible; el modelo está optimizado para CPU mediante ONNX Runtime.
- Cabe en GPU consumer: sí, cualquier GPU con al menos 1 GB de memoria podría ejecutarlo, aunque no es el objetivo principal de esta build.
- Opciones de despliegue: sherpa-onnx (ONNX Runtime), con soporte para CPU y posible ejecución en GPU mediante providers de ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| Shenava FastConformer 115M (esta build) | 115M | no disponible | fa | Apache 2.0 | ONNX (int8) |
| Whisper small | 244M | 30 s de audio | multilingüe | MIT | PyTorch, ONNX, GGML |
| Vosk models (persa) | no disponible | no disponible | fa | Apache 2.0 | Kaldi/ONNX |
| NeMo FastConformer (varios tamaños) | desde 10M | no disponible | multilingüe | Apache 2.0 | NeMo, ONNX |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo Shenava para comparar métricas de precisión (WER) con alternativas. Whisper small es multilingüe y más pesado; los modelos Vosk para persa son una alternativa ligera, pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para persa; no soporta otros idiomas.
- No se han publicado métricas de precisión (WER) ni benchmarks, por lo que se desconoce su calidad real en condiciones diversas.
- La cuantización int8 puede degradar ligeramente la precisión respecto al modelo original en fp32.
- Riesgo de alucinación en transcripciones: como todo modelo ASR, puede generar texto incorrecto en audio con ruido, acentos marcados o vocabulario especializado.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos no especificados, pueden existir sesgos inherentes al corpus.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales.
- La model card es muy escasa; no hay información sobre el proceso de conversión, validación o limitaciones específicas de esta build.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- [Hugging Face: sepehrdarvishi/shenava-fastconformer-115m-sherpa-onnx](https://huggingface.co/sepehrdarvishi/shenava-fastconformer-115m-sherpa-onnx)
- [Modelo original: Reza2kn/shenava-fa-fastconformer-115m](https://huggingface.co/Reza2kn/shenava-fa-fastconformer-115m)
- [Repositorio sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx)
- [VisualEars (organización del autor original)](https://huggingface.co/VisualEars)
