# palli23/wav2vec2-base-samromur2105-10h

## Resumen

wav2vec2-base-samromur2105-10h es un modelo de reconocimiento automático del habla (ASR) para islandés, desarrollado por Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik. Se trata de un ajuste fino de la arquitectura wav2vec2-base sobre el corpus Samrómur 21.05, concretamente sobre un subconjunto de 10 horas de audio, y forma parte del conjunto de checkpoints de escalado del estudio "Scaling Smaller ASR Models Against Multilingual ASR Giants", pendiente de revisión para ICASSP 2027.

El modelo aborda un problema clásico de las lenguas de bajos recursos: la disponibilidad limitada de datos transcritos frente a los grandes modelos multilingües. Con 94,4 millones de parámetros, es un modelo compacto que prioriza la eficiencia y el entrenamiento con pocas horas de audio, lo que lo hace relevante para investigadores que evalúan hasta qué punto un modelo pequeño y específico de dominio puede competir con sistemas multilingües de mayor tamaño en islandés.

La relevancia actual del checkpoint radica en su papel dentro de una serie de ablaciones controladas de escalado (distintas cantidades de horas de Samrómur), que permite analizar la relación entre volumen de datos y calidad de transcripción en una lengua de bajos recursos. El repo ocupa 0,4 GB y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-base (transformer convolucional + encoder Transformer, preentrenamiento auto-supervisado) |
| Parametros totales | 94.403.241 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada expresada en muestras de audio, no en tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | islandés (is) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-base: un extractor de características convolucional que procesa la forma de onda de audio en bruto y un encoder Transformer que genera representaciones contextuales, sobre las que se aplica una cabeza de clasificación CTC para la transcripción. El preentrenamiento auto-supervisado original de wav2vec2 se ha adaptado mediante ajuste fino supervisado sobre audio transcrito de islandés.

El entrenamiento se realizó sobre un subconjunto de 10 horas del corpus Samrómur 21.05, un conjunto de habla leída en islandés. No se dispone de información sobre el número total de tokens de audio, la composición detallada del dataset ni sobre el uso de técnicas de alineación, RLHF o decodificación especulativa. La model card únicamente indica la pertenencia al conjunto de checkpoints de escalado del estudio citado, sin detallar hiperparámetros, épocas ni estrategia de aumento de datos.

## Capacidades

- Reconocimiento automático del habla en islandés a partir de audio en bruto.
- Transcripción de habla leída, coherente con el dominio del corpus Samrómur.
- Salida CTC a nivel de carácter o subpalabra (según la configuración del tokenizador del checkpoint, no detallada en la información disponible).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad monolingüe: únicamente islandés.
- No incluye modo de razonamiento, visión ni audio generativo; es un modelo exclusivamente de entrada de audio y salida de texto.

## Casos de uso

- Transcripción de entrevistas y grabaciones de investigación en islandés: el modelo puede convertir audio de habla leída en texto para análisis cualitativo, aprovechando su ajuste específico al dominio de Samrómur.
- Subtitulado automático de contenido audiovisual islandés: adecuado para material con habla clara y poco ruido, donde un modelo compacto de 94 millones de parámetros ofrece un coste de inferencia bajo.
- Prototipado rápido de pipelines ASR para lenguas de bajos recursos: sirve como línea base reproducible en experimentos de escalado de datos, al ser parte de una serie de checkpoints con distintos volúmenes de horas.
- Evaluación comparativa frente a modelos multilingües grandes: permite medir la brecha de calidad entre un sistema pequeño específico y sistemas como Whisper en islandés, tal como plantea el artículo asociado.
- Investigación en lingüística computacional islandesa: útil para generar transcripciones anotables y estudiar fenómenos fonéticos o morfológicos a partir de corpus de habla.
- Despliegue en entornos con recursos limitados: al tener 94 millones de parámetros, puede ejecutarse en CPU o GPU de gama baja para tareas de transcripción por lotes, siempre que el dominio de audio sea similar al de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) para los 94,4 millones de parámetros; en fp16 aproximadamente 0,2 GB de pesos más memoria de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (pipeline de ASR), ONNX Runtime, TorchScript; no se dispone de confirmación de soporte en vLLM, llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-base-samromur2105-10h | 94,4 M | no disponible | islandés | cc-by-sa-4.0 | Hugging Face |
| wav2vec2-base (original, Facebook) | 94,4 M | no disponible | multilingüe (preentrenado) | MIT | Hugging Face |
| Whisper small (OpenAI) | 244 M | 30 s de audio | multilingüe (99 idiomas) | MIT | Hugging Face, OpenAI |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio | multilingüe (99 idiomas) | MIT | Hugging Face, OpenAI |

La comparación con Whisper es la más relevante para el propósito del artículo: el checkpoint aquí descrito es entre 2,5 y 16 veces más pequeño que las variantes small y large-v3, respectivamente, y está especializado en un único idioma. No se dispone de métricas de WER comparativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con 10 horas de audio de habla leída en islandés: el rendimiento fuera de ese dominio (habla espontánea, acentos, ruido ambiental) puede degradarse notablemente.
- Sesgos de dominio y de hablantes: la composición del subconjunto de Samrómur no está detallada, por lo que se desconoce la representatividad de edades, géneros y dialectos.
- Riesgo de alucinación y errores de transcripción: como todo modelo CTC, puede producir sustituciones, omisiones e inserciones, especialmente en palabras poco frecuentes o nombres propios.
- Licencia cc-by-sa-4.0: permite uso comercial, pero exige atribución y que las obras derivadas se distribuyan bajo la misma licencia, lo que puede condicionar su integración en productos propietarios.
- Modelo monolingüe: no transcribe otros idiomas y puede generar salidas erróneas si se le presenta audio en otra lengua.
- Sin información sobre benchmarks publicados: no es posible validar su calidad frente a alternativas sin ejecutar una evaluación propia.
- Estado del artículo: pendiente de revisión para ICASSP 2027, por lo que los resultados del estudio asociado aún no son definitivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/wav2vec2-base-samromur2105-10h
- Glóð (financiador): https://glod.ai
- Corpus Samrómur: no disponible en la información proporcionada
- Artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants": no disponible en la información proporcionada
- Paper original de wav2vec2: no disponible en la información proporcionada
