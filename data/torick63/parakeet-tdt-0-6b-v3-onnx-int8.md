# Torick63/parakeet-tdt-0.6b-v3-onnx-int8

## Resumen

Parakeet TDT 0.6B v3 ONNX int8 es una conversión al formato ONNX con cuantización de 8 bits del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet TDT 0.6B v3, un sistema NeMo Conformer con decodificación Token-and-Duration Transducer (TDT) entrenado por NVIDIA. Esta copia concreta la mantiene el usuario Torick63 para su aplicación de escritorio de entrenamiento de idiomas y traducción, y es un volcado sin modificaciones de los ficheros int8 publicados originalmente por Ilya Stupakov en `istupakov/parakeet-tdt-0.6b-v3-onnx`, fijado a un commit concreto.

El modelo resuelve el problema de transcribir voz a texto en local, sin depender de servicios en la nube. Al estar exportado a ONNX e cuantizado a int8, puede ejecutarse en CPU y en GPUs de consumo con un consumo de memoria reducido, lo que lo hace adecuado para aplicaciones de escritorio que necesitan reconocimiento de voz multilingüe con baja latencia. El repositorio ocupa aproximadamente 0,7 GB e incluye tres grafos ONNX: el extractor de características log-mel, el encoder y el decoder-joiner.

La relevancia de esta ficha radica en que ofrece una vía práctica para integrar un ASR de calidad NVIDIA en pipelines propios mediante `onnx-asr`, sin necesidad de instalar el framework NeMo completo. Es importante subrayar que no se trata de un modelo nuevo ni de un ajuste fino: es una redistribución de pesos ya existentes bajo licencia CC-BY-4.0, con el mérito del modelo original para NVIDIA y el de la exportación para Ilya Stupakov.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificación Token-and-Duration Transducer (TDT) |
| Parámetros totales | 0,6 mil millones (aproximado, según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ASR por segmentos; el encoder produce un frame cada 80 ms) |
| Tipos de cuantización | int8 (ficheros `encoder-model.int8.onnx` y `decoder_joint-model.int8.onnx`) |
| Idiomas soportados | multilingüe según el modelo base; listado concreto no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (tres grafos: `nemo128.onnx`, `encoder-model.int8.onnx`, `decoder_joint-model.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet TDT 0.6B v3, un sistema ASR basado en la arquitectura NeMo Conformer, que combina bloques de autoatención con convoluciones para capturar dependencias locales y globales en la señal de audio. La decodificación utiliza un esquema Token-and-Duration Transducer (TDT), una variante de los transductores clásicos que predice conjuntamente el token de salida y su duración, lo que reduce el número de pasos de decodificación y mejora la latencia frente a los RNN-T tradicionales. El vocabulario del decoder-joiner contiene 8.193 tokens (incluido `<blk>` al final) más 5 valores de duración.

La exportación a ONNX se realizó con `model.export()` de NeMo y está pensada para la librería `onnx-asr`. El flujo es: `nemo128.onnx` convierte muestras de audio mono a 16 kHz en 128 características log-mel; `encoder-model.int8.onnx` transforma esas características en una secuencia de salida de forma (1, 1024, frames), con un frame cada 80 ms; y `decoder_joint-model.int8.onnx` implementa el decoder y el joiner TDT. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o ajuste por preferencias, ya que la model card proporcionada no los detalla.

## Capacidades

- Reconocimiento automático del habla (ASR) a partir de audio mono a 16 kHz.
- Transcripción multilingüe, heredada del modelo base NVIDIA Parakeet TDT 0.6B v3.
- Decodificación TDT con predicción conjunta de token y duración, orientada a baja latencia.
- Ejecución en CPU y GPU mediante ONNX Runtime, sin dependencia del framework NeMo en inferencia.
- Integración sencilla con la librería `onnx-asr` (`onnx_asr.load_model("nemo-parakeet-tdt-0.6b-v3")`).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento; es un modelo puramente ASR.
- No se documenta soporte explícito de puntuación, diarización ni marcas de tiempo por palabra en la información disponible.

## Casos de uso

- Aplicaciones de escritorio de aprendizaje de idiomas: el modelo transcribe la pronunciación del usuario en local y permite comparar con la referencia, gracias a su reducido tamaño (0,7 GB) y a la inferencia en CPU vía ONNX Runtime.
- Traducción asistida por voz en el escritorio: se encadena la transcripción ASR con un modelo de traducción de texto; el ASR int8 mantiene la latencia baja en equipos sin GPU dedicada.
- Subtitulado local de reuniones y clases: se procesan segmentos de audio de 16 kHz mono y se generan transcripciones sin enviar datos a la nube, lo que ayuda a cumplir requisitos de privacidad.
- Dictado por voz en editores de texto: la arquitectura TDT reduce pasos de decodificación y permite respuestas ágiles en interacción en tiempo real.
- Transcripción de notas de voz y podcasts en pipelines por lotes: el formato ONNX facilita el despliegue en contenedores y en entornos serverless con CPU.
- Prototipado rápido de sistemas ASR: la API de `onnx-asr` permite cargar el modelo con una línea y evaluar la calidad de transcripción antes de invertir en infraestructura mayor.
- Investigación en ASR multilingüe: sirve como línea base cuantizada para comparar con otros sistemas Conformer o transductores en condiciones de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño del repositorio (0,7 GB) y la cuantización int8, se espera un consumo de memoria del orden de 1 GB o inferior en inferencia, aunque no hay cifras confirmadas.
- GPU recomendadas: no disponibles en la información proporcionada; al ser ONNX int8, puede ejecutarse en CPU y en GPUs de consumo, pero no se documentan modelos concretos.
- ¿Cabe en GPU de consumo? Previsiblemente sí, dado el tamaño, pero no se confirma en la model card.
- Opciones de despliegue: ONNX Runtime a través de `onnx-asr` (`pip install onnx-asr[cpu,hub]`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 ONNX int8 (este) | ~0,6 B | no disponible | ONNX int8 | CC-BY-4.0 | Hugging Face (Torick63) |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | no disponible | NeMo / PyTorch | CC-BY-4.0 | Hugging Face (NVIDIA) |
| istupakov/parakeet-tdt-0.6b-v3-onnx | ~0,6 B | no disponible | ONNX (incluye int8) | CC-BY-4.0 | Hugging Face (Ilya Stupakov) |
| Whisper large-v3 | ~1,55 B | 30 s por segmento | PyTorch, GGML, ONNX | MIT | OpenAI / Hugging Face |

La comparación con Whisper large-v3 se incluye como referencia de categoría ASR multilingüe; no se dispone de métricas comparativas de WER en la información proporcionada, por lo que no se puede afirmar cuál es superior en precisión.

## Limitaciones y advertencias

- Es una copia sin modificaciones de otro repositorio; no hay garantía de mantenimiento, actualizaciones ni soporte por parte del autor de esta copia.
- No se documentan los idiomas concretos soportados ni el rendimiento por idioma; el listado multilingüe del modelo base no se detalla en la model card.
- Riesgo de alucinación y errores de transcripción inherente a todo sistema ASR, especialmente con audio ruidoso, acentos no representados en el entrenamiento o vocabulario técnico.
- No se dispone de información sobre sesgos demográficos, acústicos o lingüísticos del modelo base.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es obligatorio acreditar a NVIDIA como autor del modelo y a Ilya Stupakov como autor de la exportación, y a Torick63 por esta copia concreta.
- El modelo está pensado para audio mono a 16 kHz; otras frecuencias o canales requieren preprocesado previo.
- No se documentan marcas de tiempo, diarización ni puntuación automática; si se necesitan, habrá que añadirlas en posprocesado.
- Al ser una cuantización int8, puede haber una ligera pérdida de precisión frente a los pesos originales en float, aunque no se cuantifica en la información disponible.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/Torick63/parakeet-tdt-0.6b-v3-onnx-int8
- Modelo base original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Exportación ONNX original: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
