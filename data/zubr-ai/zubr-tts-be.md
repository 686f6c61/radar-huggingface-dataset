# Zubr-AI/zubr-tts-be

## Resumen

Zubr TTS BE es un modelo de síntesis de voz (text-to-speech) desarrollado por Zubr-AI, especializado en el idioma bielorruso (`be`). Convierte texto escrito en audio con voz masculina natural, y está construido sobre la arquitectura OmniVoice de k2-fsa, que a su vez se apoya en el backbone del modelo de lenguaje Qwen3-0.6B (~0,6 mil millones de parámetros). Se distribuye como un ajuste fino del modelo base `k2-fsa/OmniVoice`.

El modelo resuelve la necesidad de síntesis de voz de calidad para bielorruso, un idioma con escasa representación en herramientas TTS comerciales. Con 612.577.288 parámetros reales en safetensors y un peso de aproximadamente 2,45 GB en fp32, está diseñado para ejecutarse en hardware de consumo, incluidos portátiles, lo que lo hace accesible para desarrolladores individuales y proyectos de investigación con presupuesto limitado.

Es relevante ahora porque combina una arquitectura de modelo de lenguaje compacta (Qwen3-0.6B) con adaptación a voz, siguiendo la tendencia de speech language models que unifican generación de texto y audio. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, y su distribución en un único archivo `model.safetensors` simplifica el despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | OmniVoice (basada en Qwen3-0.6B), speech language model |
| Parámetros totales | 612.577.288 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en fp32 safetensors) |
| Idiomas soportados | bielorruso (`be`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura OmniVoice de k2-fsa, un speech language model que parte del backbone de Qwen3-0.6B y se adapta para generación de voz. La cadena de derivación es: Qwen3-0.6B (modelo de lenguaje base) → k2-fsa/OmniVoice (adaptación a generación de voz) → Zubr-AI/zubr-tts-be (ajuste fino para bielorruso con voz masculina). El repositorio incluye `chat_template.jinja`, lo que indica que la generación de voz se invoca mediante un template de chat aplicado al modelo, tratando la síntesis como una tarea de generación condicionada por prompt.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye `train_config.json` (~1,5 kB) y `optimizer.bin` (~4,9 GB) como artefactos de entrenamiento, pero los detalles concretos del proceso no están documentados en la model card. No se han publicado innovaciones técnicas específicas más allá de la propia arquitectura OmniVoice.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en bielorruso.
- Generación de audio con voz masculina natural.
- Distribución en archivo único safetensors, lo que facilita la carga con `transformers`.
- Invocación mediante chat template (`chat_template.jinja`), lo que permite formatear prompts de forma estandarizada.
- Ejecución tanto en GPU (CUDA) como en CPU, aunque más lenta en esta última.
- No soporta reconocimiento de voz (ASR), generación de texto conversacional ni procesamiento de imágenes, según advierte el autor.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del bielorruso.

## Casos de uso

- Audiolibros y narración en bielorruso: el modelo genera voz masculina natural a partir de texto, adecuado para convertir obras literarias o documentos largos en audio con una sola pasada por fragmentos.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones que conviertan texto bielorruso en voz, aprovechando que el modelo cabe en hardware de consumo.
- Locuciones para medios y podcasts: generación de introducciones, cuñas o segmentos narrados en bielorruso sin necesidad de un locutor humano, con coste de infraestructura bajo.
- Aprendizaje de idiomas: creación de materiales de escucha en bielorruso para estudiantes, con pronunciación consistente y controlable mediante texto.
- Sistemas de anuncios y señalética sonora: síntesis de mensajes pregrabados para transporte público, comercios o espacios públicos donde se requiera bielorruso.
- Prototipado de asistentes de voz: al ejecutarse en portátiles y GPUs de consumo, permite iterar rápidamente en el desarrollo de interfaces de voz en bielorruso antes de escalar a producción.
- Investigación en TTS de bajos recursos: servir como punto de partida para ajustes finos en otras lenguas minoritarias, dado su tamaño compacto y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en fp32 (pesos de ~2,45 GB más overhead de activaciones y contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo, e incluso en portátiles con GPU integrada o en CPU (más lento).
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) con `torch_dtype=torch.float32`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. El autor indica que la ejecución en CPU es más lenta que en GPU, sin cifras concretas.
- Espacio en disco: ~2,5 GB para pesos de inferencia; ~7,5 GB si se descargan los artefactos de entrenamiento.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `k2-fsa/OmniVoice` es el referente directo, pero no se han publicado datos comparativos de rendimiento, contexto o benchmarks frente a alternativas TTS para bielorruso.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zubr-AI/zubr-tts-be | 612.577.288 | no disponible | Apache 2.0 | Hugging Face |
| k2-fsa/OmniVoice (base) | ~0,6B (Qwen3-0.6B) | no disponible | no disponible en la información | Hugging Face |
| Alternativas TTS para bielorruso | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta bielorruso (`be`); no se documenta soporte para otros idiomas.
- Está diseñado exclusivamente para síntesis de voz; no sirve para ASR, chat ni procesamiento de imágenes.
- La voz es masculina; aunque el repositorio incluye un ejemplo de voz femenina (`primer2.mp3`), la model card describe el modelo como de voz masculina, lo que puede generar confusión sobre el control de la voz.
- No se documentan sesgos conocidos, pero al ser un ajuste fino sobre un modelo de lenguaje, puede heredar sesgos del corpus de entrenamiento, no especificado.
- Riesgo de alucinación en la pronunciación: al tratarse de un speech language model basado en un LLM, podría generar audio inesperado ante entradas fuera de distribución o texto mal formateado.
- No se especifican limitaciones de longitud de contexto ni de texto de entrada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad o adecuación del modelo para producción.
- El repositorio contiene artefactos de entrenamiento (`optimizer.bin`, `scheduler.bin`, `random_states_0.pkl`) que no deben descargarse para inferencia; incluirlos incrementa el tamaño a ~7,5 GB.
- No se documentan procesos de evaluación objetiva (MOS, WER) ni benchmarks, lo que dificulta comparar su calidad con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Zubr-AI/zubr-tts-be
- Repositorio referenciado en la model card: https://huggingface.co/alekringtonnn-ai/zubr-tts-be
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Modelo de lenguaje subyacente: https://huggingface.co/Qwen/Qwen3-0.6B
- Ejemplo de voz masculina: https://huggingface.co/alekringtonnn-ai/zubr-tts-be/blob/main/primer1.mp3
- Ejemplo de voz femenina: https://huggingface.co/alekringtonnn-ai/zubr-tts-be/blob/main/primer2.mp3
- Modelo ASR relacionado: https://huggingface.co/alekringtonnn-ai/zubr-whisper
- Modelo conversacional relacionado: https://huggingface.co/alekringtonnn-ai/zubr-mini-1.9-3b
