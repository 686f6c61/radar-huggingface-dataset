# writethenrewrite/nb-whisper-large-mlx-fp16

## Resumen

nb-whisper-large-mlx-fp16 es una conversión del modelo Whisper large de OpenAI al formato MLX en precisión fp16, publicada por el usuario writethenrewrite en Hugging Face. El nombre sugiere una variante orientada a noruego bokmål (prefijo "nb"), aunque la model card no incluye ninguna descripción, por lo que esta interpretación no está confirmada por el autor. El repositorio tiene un tamaño de 6,2 GB, coherente con los pesos de Whisper large en fp16.

Whisper es un modelo de reconocimiento automático del habla (ASR) basado en una arquitectura encoder-decoder transformer, entrenado por OpenAI sobre 680.000 horas de audio débilmente supervisado. La variante MLX está pensada para ejecutarse de forma nativa en hardware Apple Silicon mediante el framework MLX de Apple, lo que permite inferencia local en Macs sin necesidad de CUDA.

La relevancia de esta ficha es limitada: se trata de una conversión comunitaria sin documentación, sin métricas publicadas y con cero descargas en el momento de la consulta. Resulta útil únicamente como artefacto para experimentar con Whisper en MLX, no como modelo de referencia para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large, presumiblemente) |
| Parametros totales | no disponible (Whisper large ronda los 1.550 M, no confirmado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | fp16 (según el nombre del repositorio); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (fp16); safetensors no confirmado |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura en la model card, que únicamente declara la licencia MIT. Por el nombre del repositorio y el tamaño (6,2 GB), se infiere que se trata de una conversión de los pesos de Whisper large al formato MLX en precisión fp16, pero el autor no documenta el proceso de conversión, la versión de origen ni los scripts utilizados.

Tampoco hay datos sobre el entrenamiento original, el dataset empleado ni posibles ajustes finos. Si el prefijo "nb" corresponde a noruego bokmål, podría tratarse de un fine-tuning sobre Whisper large, pero esta hipótesis no está respaldada por ninguna información del repositorio.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto), asumiendo que se trata de Whisper.
- Traducción de audio a texto en inglés, capacidad nativa de Whisper (no confirmada para esta conversión).
- Detección de idioma y transcripción multilingüe, si se mantienen las capacidades del modelo base.
- Ejecución en hardware Apple Silicon mediante MLX.
- No hay información sobre tool calling, agentes, visión, audio adicional ni modos de razonamiento.

## Casos de uso

- Transcripción local en Mac: ejecutar el modelo con MLX permite transcribir audio sin enviar datos a servicios en la nube, útil para entornos con requisitos de privacidad.
- Prototipado de pipelines ASR en Apple Silicon: sirve para validar flujos de transcripción antes de migrar a despliegues con CUDA.
- Subtitulado de vídeos en local: generar transcripciones con marcas de tiempo para postproducción en estaciones de trabajo Mac.
- Investigación sobre formatos MLX: comparar el rendimiento de Whisper en MLX frente a otras implementaciones (PyTorch, whisper.cpp).
- Evaluación de conversiones comunitarias: analizar la calidad de la conversión fp16 frente al modelo original de OpenAI.
- Docencia y experimentación: usar un modelo ASR conocido en un framework ligero para prácticas de despliegue en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; en Apple Silicon se usa memoria unificada. El repositorio ocupa 6,2 GB, por lo que se recomienda al menos 8 GB de memoria unificada para cargar los pesos en fp16.
- GPU recomendadas: chips Apple M1/M2/M3/M4 con al menos 8 GB de memoria unificada; no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente; en GPUs NVIDIA requeriría una conversión adicional, no documentada.
- Opciones de despliegue: framework MLX de Apple; no hay información sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nb-whisper-large-mlx-fp16 | no disponible (presumiblemente ~1.550 M) | ventanas de 30 s (Whisper) | MIT | Hugging Face, formato MLX |
| openai/whisper-large-v3 | ~1.550 M | ventanas de 30 s | MIT | Hugging Face, safetensors/PyTorch |
| whisper.cpp (conversión GGML de Whisper) | ~1.550 M en large | ventanas de 30 s | MIT | Repositorio GitHub, formato GGML |

La comparativa se basa en el modelo base presumido; el autor no aporta datos que permitan diferenciar el rendimiento de esta conversión frente a las alternativas.

## Limitaciones y advertencias

- La model card está prácticamente vacía: no hay descripción, idiomas, métricas ni instrucciones de uso.
- No se confirma que el modelo sea realmente Whisper large ni que el prefijo "nb" implique noruego bokmål.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- Al ser una conversión comunitaria, puede contener errores de conversión de pesos no detectados.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios largos o habla no vista durante el entrenamiento.
- Licencia MIT declarada, lo que permite uso comercial, pero sin garantías del autor sobre el origen de los pesos.
- No hay información sobre sesgos, calidad por idioma ni limitaciones específicas de esta conversión.

## Enlaces

- [Hugging Face: writethenrewrite/nb-whisper-large-mlx-fp16](https://huggingface.co/writethenrewrite/nb-whisper-large-mlx-fp16)
- [Repositorio de MLX (Apple)](https://github.com/ml-explore/mlx)
- [Paper de Whisper (OpenAI)](https://arxiv.org/abs/2212.04356)
- [Repositorio de Whisper en OpenAI](https://github.com/openai/whisper)
- [Modelo base presumido: openai/whisper-large-v3](https://huggingface.co/openai/whisper-large-v3)
