# sakasegawa/cohere-transcribe-2.0-nano-GGUF

## Resumen

cohere-transcribe-2.0-nano-GGUF es la conversión a formato GGUF del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario sakasegawa. El modelo original lo desarrolla Cohere Labs y combina un codificador FastConformer de aproximadamente 450 millones de parámetros con un decodificador Transformer, orientado a transcripción multilingüe con puntuación y mayúsculas en 14 idiomas. Esta versión GGUF está empaquetada específicamente para speech.cpp 0.13.0 o superior, una implementación propia que no es compatible con llama.cpp, Ollama ni LM Studio.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de calidad en hardware modesto: el archivo Q4_K ocupa solo 0,27 GB y el Q8_0 0,49 GB, lo que facilita el despliegue en CPU, macOS con Metal, Windows y Linux con Vulkan, e incluso en GPUs de consumo. Frente a alternativas ASR de mayor tamaño, ofrece un equilibrio interesante entre precisión, latencia y huella de memoria para transcripción en producción.

El modelo soporta 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino), detección automática de idioma y modos de transcripción con o sin muletillas. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador FastConformer + decodificador Transformer |
| Parámetros totales | 455.945.095 (aproximadamente 456M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio segmentado en trozos de hasta 35 s) |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (exclusivo de speech.cpp; no compatible con llama.cpp, Ollama ni LM Studio) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder: un codificador FastConformer de aproximadamente 450M de parámetros procesa el audio y un decodificador Transformer genera el texto. El pipeline incluye un frontend de procesamiento de audio, el codificador, el decodificador, el vocabulario y las cabezas de alineación (alignment heads) que en la implementación oficial permiten el timestamps por palabra. En esta conversión GGUF se conservan las cabezas de alineación para una futura versión de speech.cpp, aunque la herramienta todavía no realiza alineación temporal de palabras.

El modelo original está entrenado para transcripción con puntuación y mayúsculas, con soporte de modos de salida (texto limpio sin muletillas o transcripción palabra por palabra). Los detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. La conversión GGUF preserva el comportamiento del modelo original: según la model card, speech.cpp produce con decodificación greedy la misma salida de texto que la implementación de referencia en transformers (`cohere_asr_v2`).

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas con puntuación y mayúsculas.
- Detección automática de idioma cuando no se fuerza uno concreto; el resultado no etiqueta el idioma detectado.
- Modo de transcripción "clean" que elimina muletillas y produce texto más limpio.
- Transcripción palabra por palabra (word for word) en modo estándar.
- Procesamiento de audio largo: los archivos de más de 30 s se dividen en fragmentos de hasta 35 s en puntos de silencio, replicando el procesador oficial.
- Ejecución en CPU, macOS con Metal y Windows/Linux con Vulkan mediante speech.cpp.
- Servidor HTTP integrado (`speech serve`) para despliegue como servicio.
- No dispone de tool calling, capacidades de agente, visión ni audio generativo; es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y actas: el modelo divide automáticamente audio largo en fragmentos de hasta 35 s en puntos de silencio, lo que permite transcribir grabaciones de reuniones de forma fiable con el archivo Q8_0 (0,49 GB) en CPU.
- Subtitulado multilingüe: con 14 idiomas y detección automática, se puede usar para generar subtítulos en vídeos de distintos idiomas forzando el idioma cuando se conoce para mayor precisión en clips cortos.
- Atención al cliente y análisis de llamadas: el modo "clean" elimina muletillas y produce texto legible para alimentar sistemas de análisis de sentimiento o resumen posterior.
- Dictado y notas de voz: el tamaño reducido (Q4_K de 0,27 GB) permite ejecutarlo en portátiles sin GPU dedicada, integrado en aplicaciones de escritura por voz.
- Investigación lingüística y corpus de habla: la licencia Apache 2.0 y la ejecución local facilitan la transcripción de corpus en 14 idiomas sin depender de servicios en la nube.
- Despliegue en servidores modestos: `speech serve` expone un servidor HTTP que puede correr en una máquina con CPU y poca memoria, adecuado para microservicios de transcripción bajo demanda.
- Transcripción en tiempo casi real en dispositivos: con Vulkan o Metal, el modelo puede ejecutarse en GPUs de consumo y en equipos Apple Silicon, útil para aplicaciones de accesibilidad o asistentes de voz locales.

## Benchmarks y rendimiento

La model card menciona una validación en el dataset asr-ja-bench v1.1 con 18.318 enunciados en japonés (23,4 horas), pero el texto proporcionado se corta antes de ofrecer los resultados numéricos. No se han publicado resultados completos de benchmarks (WER, MMLU, etc.) en la información disponible.

| Benchmark | Resultado |
|---|---|
| asr-ja-bench v1.1 (japonés) | datos no disponibles (mención sin cifras) |
| FLEURS (validación cualitativa) | coincidencia con la implementación oficial en texto; sin cifras de WER |

## Requisitos de hardware

- VRAM estimada: no aplica estrictamente al ser ejecutable en CPU; el archivo Q4_K ocupa 0,27 GB y el Q8_0 0,49 GB en disco y memoria.
- GPU recomendadas: RTX 2080 (validada con Vulkan en la model card), GPUs Apple Silicon con Metal (validado en Apple M5), cualquier GPU compatible con Vulkan.
- Cabe en GPU de consumo: sí, con menos de 1 GB de memoria para los pesos en Q8_0 o inferiores.
- Opciones de despliegue: exclusivamente speech.cpp 0.13.0 o superior (CLI `speech asr`, servidor `speech serve`); no compatible con vLLM, llama.cpp, Ollama, TGI ni LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada; la model card indica que la CPU en F32 sobre Apple M5 produce los ids y texto oficiales en las seis peticiones de validación, pero sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto de audio | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano (este, GGUF) | ~456M | 14 | fragmentos de hasta 35 s | Apache 2.0 | GGUF (speech.cpp) |
| Whisper large-v3 | ~1.550M | ~99 | 30 s | MIT | safetensors, GGUF, etc. |
| Whisper small | ~244M | ~99 | 30 s | MIT | safetensors, GGUF, etc. |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de precisión (WER) frente a Whisper u otros modelos ASR. La comparativa se limita a parámetros, idiomas, licencia y formato de despliegue.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos solo funcionan en speech.cpp 0.13.0 o superior; no se pueden cargar en llama.cpp, Ollama, LM Studio ni otras herramientas que lean GGUF.
- Sin alineación temporal de palabras: las cabezas de alineación se conservan pero speech.cpp todavía no genera timestamps por palabra.
- Precisión variable según idioma y duración: la model card del modelo original indica que forzar el idioma es más preciso en clips de menos de 4 s; en detección automática el resultado no indica el idioma detectado.
- Riesgo de alucinación en audio con ruido o silencios largos, inherente a los modelos ASR encoder-decoder.
- Sesgos lingüísticos y acústicos no documentados en la información disponible; el rendimiento puede variar entre los 14 idiomas soportados.
- La segmentación automática en fragmentos de hasta 35 s puede cortar palabras en fronteras de fragmento si no hay silencios claros.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano.
- El repositorio tiene pocas descargas (709) y un solo "like", lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/sakasegawa/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación de Cohere Transcribe en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/cohere-transcribe.md
- Documentación CLI: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Dataset asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
