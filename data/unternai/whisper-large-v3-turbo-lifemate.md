# UnternAI/whisper-large-v3-turbo-LifeMate

## Resumen

LifeMate Whisper Large V3 Turbo v2 es un checkpoint de reconocimiento automático del habla (ASR) de 808.878.080 parámetros, obtenido mediante ajuste fino de `openai/whisper-large-v3-turbo`. Lo desarrolla Team TrustedAI y lo publica UnternAI (laboratorio independiente de IA aplicada) como parte de su solución LifeMate, ganadora del Zalo AI Challenge 2026. El modelo está especializado en peticiones cortas de asistente de voz en vietnamita, incluyendo habla que mezcla vietnamita con nombres y términos en inglés.

Su relevancia radica en que no funciona como transcriptor aislado, sino como el primer eslabón de un sistema denominado Fusion-in-Thought: el modelo genera una transcripción en vietnamita y, cuando discrepa de la salida de un segundo modelo (Gipformer), el sistema conserva ambas transcripciones etiquetadas para que un agente posterior resuelva la ambigüedad usando el historial de diálogo y los resultados de herramientas.

El checkpoint se distribuye en formato safetensors en BF16, con licencia MIT, y está pensado para audio mono de 16 kHz de hasta 30 segundos de duración. El repositorio ocupa 1,6 GB y acumula 63 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con espectrograma log-Mel como entrada), variante large-v3-turbo |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como ventana de tokens; la entrada de audio está limitada a 30 segundos mono a 16 kHz y la generación a 225 tokens nuevos |
| Tipos de cuantizacion | pesos publicados en BF16 (safetensors); el runtime de referencia carga en FP32 sobre CUDA; no se documentan otras cuantizaciones |
| Idiomas soportados | vietnamita (`vi`), con mezcla de términos y nombres en inglés en el entrenamiento |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |
| Modelo base | openai/whisper-large-v3-turbo |
| Pipeline | automatic-speech-recognition |
| Libreria | transformers |
| Tamano del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3-turbo: un transformer encoder-decoder que recibe un espectrograma log-Mel y genera tokens de texto, con la particularidad de que la variante turbo reduce el número de capas del decoder respecto a large-v3, lo que explica el total de 808.878.080 parámetros. El modelo se ajustó en su totalidad (todos los parámetros de Whisper), no mediante adaptadores.

El ajuste fino se realizó durante tres épocas (2.313 pasos), con tasa de aprendizaje de `1e-5` y tamaño de lote de 16. La receta incluyó enunciados sintéticos con términos en inglés y un 30 % de replay de voz externa en vietnamita. La decodificación de referencia es greedy (`num_beams=1`, `do_sample=False`), con `language="vi"`, `task="transcribe"`, `return_timestamps=False` y `max_new_tokens=225`. No se documenta el uso de RLHF ni DPO en el proceso.

## Capacidades

- Reconocimiento automático del habla en vietnamita para peticiones cortas de asistente de voz.
- Manejo de habla con mezcla de vietnamita e inglés, en particular nombres propios y términos técnicos.
- Generación de una transcripción primaria que alimenta un esquema de fusión de dos modelos (Fusion-in-Thought), en el que se conservan dos transcripciones etiquetadas cuando los modelos discrepan tras la normalización.
- Integración como componente de un agente: la transcripción se pasa a un agente separado que interpreta la intención usando historial de diálogo y resultados de herramientas.
- Decodificación greedy determinista, adecuada para pipelines reproducibles.
- No se documentan capacidades de tool calling, visión, audio más allá de ASR ni razonamiento multi-paso dentro del propio modelo.

## Casos de uso

- Asistentes de voz en vietnamita para tareas cortas: el modelo transcribe enunciados de hasta 30 segundos, que es el perfil exacto para el que fue ajustado, y entrega el texto a un agente que ejecuta la intención.
- Dictado de nombres y términos en inglés dentro de frases en vietnamita: el entrenamiento con enunciados sintéticos que mezclan ambos idiomas lo hace adecuado para capturar nombres propios, marcas o términos técnicos que un ASR solo-vietnamita suele deformar.
- Sistemas de atención al cliente con reconocimiento de voz: al combinarse con el segundo modelo del esquema Fusion-in-Thought, el sistema puede marcar las transcripciones dudosas y pedir confirmación o resolver la ambigüedad con el historial de conversación.
- Pipelines de evaluación de ASR en vietnamita: el checkpoint sirve como referencia ajustada para comparar WER en dominios de voz de asistente frente al Whisper large-v3-turbo original.
- Prototipado de agentes de voz en entornos de competición o investigación: con licencia MIT y pesos safetensors, se integra directamente en `transformers` sin restricciones de uso comercial.
- Transcripción offline en dispositivos o servidores sin acceso a red: la model card documenta el uso pasando el directorio local del checkpoint a `from_pretrained`, lo que permite despliegues aislados.
- Generación de datos de entrenamiento para agentes: las transcripciones etiquetadas del esquema de fusión pueden usarse como corpus supervisado para ajustar el agente interpretativo.

## Benchmarks y rendimiento

Los únicos datos publicados provienen de la comparación out-of-fold del equipo en el Zalo AI Challenge 2026:

| Modelo | WER |
|---|---|
| Whisper (este checkpoint) | 9,62 % |
| Gipformer | 5,27 % |
| Fusión por selección de la transcripción de menor error (con transcripción de referencia) | 3,86 % |

La cifra de 3,86 % corresponde a un oráculo que elige, por enunciado, la transcripción con menor error usando la referencia; no es el rendimiento de un sistema desplegado sin referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni tampoco WER sobre conjuntos públicos como Common Voice o FLEURS.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,2 GB en FP32 (808,9 M de parámetros) y aproximadamente 1,6 GB en BF16, sin contar el overhead de activaciones y del procesador de audio.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM para FP32; el runtime de referencia se documenta sobre CUDA con pesos en FP32.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, siempre que se disponga de CUDA y de al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` con `WhisperForConditionalGeneration` y `WhisperProcessor` es la ruta documentada; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el formato publicado es safetensors, no GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card solo indica que el runtime final usa decodificación greedy con límite de 225 tokens, lo que reduce el coste frente a búsqueda por haz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LifeMate Whisper Large V3 Turbo v2 | 808.878.080 | Audio de hasta 30 s a 16 kHz; 225 tokens de generación | WER 9,62 % (out-of-fold, vietnamita, competición) | MIT | Hugging Face, safetensors |
| openai/whisper-large-v3-turbo | no disponible en la información | Audio de hasta 30 s | no disponible | MIT | Hugging Face |
| Gipformer (UnternAI/gipformer-v3-vi-zac2026) | no disponible | no disponible | WER 5,27 % (mismo conjunto out-of-fold) | no disponible en la información | Hugging Face |

El modelo base comparte arquitectura y licencia con este checkpoint, pero no se han publicado cifras comparativas de WER en la información disponible. Frente a Gipformer, el Whisper ajustado tiene un WER notablemente peor en el mismo conjunto, y su valor dentro del sistema reside en la complementariedad de errores, no en el rendimiento individual.

## Limitaciones y advertencias

- El WER de 9,62 % es sensiblemente superior al de Gipformer (5,27 %) en la comparación del propio equipo; el modelo no debe usarse como transcriptor único cuando la precisión sea crítica.
- Incluso cuando ambos modelos coinciden, la transcripción puede contener nombres, números u horas incorrectos, según advierte la model card.
- La entrada está restringida a audio mono de 16 kHz de hasta 30 segundos; no se documenta soporte para audio más largo ni para otras frecuencias de muestreo sin remuestreo previo.
- El ajuste está orientado a vietnamita y a peticiones cortas de asistente; el rendimiento en otros dominios de audio o configuraciones de ejecución puede variar y no está medido.
- Los conjuntos de datos de la competición no se distribuyen; la reproducibilidad de las cifras requiere acceso autorizado de los organizadores.
- No se documentan análisis de sesgos, tasas de alucinación ni evaluación en acentos o dialectos del vietnamita.
- La licencia MIT permite uso comercial, pero el modelo base y los términos de la competición deben verificarse por separado antes de un despliegue en producción.
- El número de descargas (63) y de likes (0) indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnternAI/whisper-large-v3-turbo-LifeMate
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Checkpoint Gipformer: https://huggingface.co/UnternAI/gipformer-v3-vi-zac2026
- LoRA de Fusion-in-Thought: https://huggingface.co/UnternAI/Qwen3.5-4B-LifeMate-t3m-LoRA
- Repositorio de código: https://github.com/UnternAI/ZAIC2026-LifeMate
- Issues del repositorio: https://github.com/UnternAI/ZAIC2026-LifeMate/issues
- Sitio de Untern: https://untern.ai
- GitHub de Untern: https://github.com/UnternAI
