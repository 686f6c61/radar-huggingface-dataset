# RaccedAI/kitten-qwen3.5-0.8b-s2s

## Resumen

Kitten + Qwen3.5-0.8B speech-to-speech es un asistente de voz empaquetado como pipeline en cascada, publicado por RaccedAI bajo licencia Apache-2.0. No es un modelo de voz extremo a extremo, sino una orquestación de cuatro componentes existentes: Kitten ASR Small Enhanced (780 M de parámetros) para el reconocimiento de voz, Qwen3.5-0.8B cuantizado a Q4_K_M en GGUF y servido con llama.cpp para generar la respuesta textual, KittenTTS 2 nano para la síntesis de voz y Smart Turn v3.2 junto con Silero VAD para la detección de fin de turno. Todo el conjunto ocupa unos 2,2 GB en el repositorio y está pensado para ejecutarse íntegramente en un portátil.

El modelo lingüístico central tiene 772.845.888 parámetros según los metadatos del Hub y se distribuye como pesos GGUF cuantizados, mientras que el resto de componentes se ofrecen en safetensors y ONNX. La propuesta de valor es la latencia percibida: el sistema empieza a transcribir tras 0,2 s de silencio y prepara la respuesta en segundo plano, de modo que si el usuario sigue hablando el intento se descarta y, si calla, la réplica ya está lista para reproducirse.

Es relevante ahora porque demuestra que un asistente conversacional por voz con interrupción, detección semántica de turno y streaming por cláusulas puede montarse con piezas abiertas de menos de 1 GB de cómputo lingüístico, sin depender de APIs en la nube. El proyecto es no oficial y no está afiliado ni respaldado por KittenML, Alibaba/Qwen, bartowski ni Daily.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en cascada: ASR (Kitten ASR Small Enhanced) + LLM transformer (Qwen3.5-0.8B, Q4_K_M GGUF sobre llama.cpp) + TTS (KittenTTS 2 nano) + detección de turno (Smart Turn v3.2 + Silero VAD) |
| Parametros totales | 772.845.888 en el modelo de pesos completos del Hub; el LLM Qwen3.5-0.8B es el componente lingüístico principal |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M para el LLM (GGUF); el resto de componentes se distribuyen en safetensors y ONNX sin datos de cuantización adicionales |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (el componente Smart Turn v3.2 es BSD-2-Clause y Silero VAD es MIT) |
| Formato de pesos | GGUF (LLM), safetensors (ASR y TTS), ONNX (Smart Turn v3.2) |

## Arquitectura y entrenamiento

El sistema es una cascada clásica de reconocimiento, razonamiento y síntesis. La entrada de audio pasa por Silero VAD y por Smart Turn v3.2, un clasificador ONNX de 8,7 MB que decide si el turno ha terminado escuchando cómo suena el final de la intervención: 0,8 s de silencio cierran un turno que suena completo y 2 s uno que no lo parece. El audio se transcribe con Kitten ASR Small Enhanced (780 M de parámetros, 1,58 GB), la transcripción se envía a Qwen3.5-0.8B servido por llama.cpp con el GGUF Q4_K_M de bartowski (580 MB) y la respuesta se sintetiza con KittenTTS 2 nano (29 MB).

La innovación no está en el entrenamiento de un modelo nuevo, sino en la lógica de turno y streaming. Tras 0,2 s de silencio el sistema lanza la transcripción y prepara la réplica en segundo plano; si el usuario continúa hablando, ese intento se descarta. La síntesis empieza con la primera cláusula, que puede terminar en una coma, y las frases siguientes se reproducen a medida que el LLM las escribe, dentro de un único flujo de audio continuo. Con `--headphones`, medio segundo de habla del usuario detiene la respuesta y el asistente conserva únicamente la parte que el usuario llegó a escuchar. La opción experimental `--aec` aplica cancelación de eco WebRTC para operar con altavoces. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en los componentes individuales.

## Capacidades

- Conversión de voz a voz completa: reconocimiento de habla, generación de respuesta y síntesis de voz en un solo flujo.
- Entrada alternativa por texto escrito, útil para pruebas sin micrófono (`bash run.sh "What should I cook tonight?" reply.wav`).
- Detección semántica de fin de turno con Smart Turn v3.2, que distingue pausas completas de pausas a mitad de idea.
- Interrupción por voz del asistente en modo auriculares y, de forma experimental, con cancelación de eco en altavoces.
- Streaming de la respuesta por cláusulas y frases, con un único flujo de audio continuo.
- Memoria del fragmento realmente escuchado cuando el usuario interrumpe la réplica.
- Ejecución íntegra en local, sin llamadas a servicios externos una vez descargado el repositorio.
- Compatibilidad con endpoints del Hub para los botones de llama.cpp, Ollama y LM Studio, aunque estos solo arrancan el modelo de texto, no el pipeline de voz.
- Capacidades de razonamiento, código o matemáticas heredadas del LLM Qwen3.5-0.8B, no documentadas de forma específica en la información disponible.

## Casos de uso

- Asistente de voz de escritorio para consultas rápidas: el pipeline responde en torno a 1,18 s de mediana desde el final del habla hasta el primer audio, adecuado para preguntas puntuales como qué empacar para la playa o qué cocinar.
- Prototipado de interfaces conversacionales por voz: los desarrolladores pueden integrar la clase `S2S` de Python y obtener fragmentos de audio por sentencia, lo que facilita conectar el asistente con una interfaz gráfica o un bot de mensajería.
- Pruebas de detección de turno en entornos ruidosos: Smart Turn v3.2 y Silero VAD permiten evaluar cómo se comporta un asistente ante pausas naturales, algo crítico en dominios como atención al cliente telefónica.
- Evaluación de latencia en hardware de consumo: con 2,2 GB de pesos y un LLM de 580 MB en Q4_K_M, el sistema sirve para medir la viabilidad de asistentes locales en portátiles con Apple Silicon o GPUs NVIDIA antiguas como la V100.
- Automatización de respuestas habladas a partir de grabaciones: el modo `bash run.sh samples/question.wav reply.wav` procesa un turno desde un fichero de audio sin necesidad de micrófono, útil para generar respuestas de voz en lote o para pruebas de regresión.
- Base para investigación en pipelines de voz en cascada: al incluir `config.json` con el repositorio y la revisión de origen de cada fichero, resulta sencillo sustituir el ASR, el LLM o el TTS por alternativas y comparar latencias y calidades.
- Demostración educativa de asistentes con interrupción: el modo `--headphones` y la memoria de lo escuchado sirven para ilustrar patrones de diseño de diálogo con barge-in en cursos y talleres.

## Benchmarks y rendimiento

El autor publica mediciones de latencia en un M1 Pro con 32 GB, en diciembre de 2026, reproduciendo la pregunta de ejemplo como si viniera del micrófono, con siete ejecuciones por fila (`bash run.sh bench/bench_latency.py 7`):

| Desde el final del habla hasta el primer audio de respuesta | Mediana | Rango |
|---|---|---|
| Endpoint fijo de 0,7 s y después empezar a trabajar (lógica anterior) | 1,72 s | 1,60–1,85 s |
| Ventaja tras 0,2 s, primera frase completa | 1,28 s | 1,10–1,41 s |
| Ventaja tras 0,2 s, primer fragmento puede terminar en coma (por defecto) | 1,18 s | 1,04–1,36 s |

Con una pausa de 1,2 s en mitad de una pregunta, el endpoint fijo respondió solo a la primera mitad, mientras que la lógica de turno semántico evitó ese corte. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni métricas de ASR o TTS) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el LLM en Q4_K_M ocupa 580 MB; el ASR en safetensors, 1,58 GB; el TTS, 29 MB; Smart Turn, 8,7 MB. El total del repositorio es de 2,2 GB, por lo que la inferencia completa cabe holgadamente en 8 GB de memoria unificada o VRAM.
- GPU recomendadas: probado en un M1 Pro de 32 GB y en Linux con una NVIDIA V100. Cualquier GPU NVIDIA Turing o posterior debería funcionar con la compilación CUDA de llama.cpp.
- GPU antiguas: una V100 u otra NVIDIA anterior a Turing requiere sustituir torch 2.15 por 2.14.1, la última versión con kernels para esas arquitecturas, tras la primera ejecución.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más, y en portátiles Apple Silicon; el ASR necesita gcc en Linux para compilar un helper de torch en la primera ejecución.
- Opciones de despliegue: llama.cpp (`llama-server`) para el LLM, con el resto gestionado por el script `run.sh` y el paquete `s2s`; los botones del Hub para llama.cpp, Ollama o LM Studio solo arrancan el modelo de texto, no el pipeline de voz.
- Latencia: mediana de 1,18 s desde el final del habla hasta el primer audio en M1 Pro; no se dispone de datos de throughput ni de latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitten + Qwen3.5-0.8B s2s | Pipeline en cascada ASR + LLM + TTS | 772.845.888 (LLM Q4_K_M de 580 MB) | No disponible | Apache-2.0 (Smart Turn BSD-2-Clause, Silero VAD MIT) | Hugging Face, 516 descargas, 3 likes |
| Qwen3.5-0.8B | LLM transformer de texto | 0,8 B | No disponible | Apache-2.0 | Hugging Face (componente individual) |
| Kitten ASR Small Enhanced | ASR | 780 M | No aplica | Apache-2.0 | Hugging Face (componente individual) |
| KittenTTS 2 nano | TTS | No disponible | No aplica | Apache-2.0 | Hugging Face (componente individual) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- Es un proyecto comunitario no oficial, sin afiliación ni respaldo de KittenML, Alibaba/Qwen, bartowski ni Daily.
- No es un modelo de voz extremo a extremo: la calidad final depende de la suma de errores de ASR, LLM y TTS, y los fallos de transcripción se propagan a la respuesta.
- La opción `--aec` es experimental y puede comportarse de forma distinta según el equipo de audio y el entorno acústico.
- La latencia medida (1,18 s de mediana) corresponde a un M1 Pro con 32 GB; en hardware inferior puede aumentar y no se han publicado cifras para otras plataformas.
- Las GPU NVIDIA anteriores a Turing requieren un paso manual de instalación de torch 2.14.1; sin él la inferencia falla con `CUDA error: no kernel image is available`.
- Los botones de despliegue del Hub para llama.cpp, Ollama o LM Studio solo ejecutan el modelo de texto, no el pipeline de voz completo, lo que puede inducir a error.
- No se han publicado métricas de calidad (WER del ASR, MOS del TTS, evaluaciones del LLM) ni datos sobre sesgos o tasa de alucinación.
- La licencia Apache-2.0 permite uso comercial, pero el componente Smart Turn v3.2 es BSD-2-Clause y Silero VAD es MIT, por lo que conviene revisar cada licencia al redistribuir.

## Enlaces

- Repositorio del pipeline: https://huggingface.co/RaccedAI/kitten-qwen3.5-0.8b-s2s
- Kitten ASR Small Enhanced: https://huggingface.co/KittenML/kitten-asr-small-enhanced
- Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- KittenTTS 2 nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- Smart Turn v3: https://huggingface.co/pipecat-ai/smart-turn-v3
- Guía de compilación CUDA de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md#cuda
- Documentación de uv: https://docs.astral.sh/uv/
- Muestras de audio: https://huggingface.co/RaccedAI/kitten-qwen3.5-0.8b-s2s/resolve/main/samples/question.wav y https://huggingface.co/RaccedAI/kitten-qwen3.5-0.8b-s2s/resolve/main/samples/reply.wav
