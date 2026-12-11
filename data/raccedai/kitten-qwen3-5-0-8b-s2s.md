# RaccedAI/kitten-qwen3.5-0.8b-s2s

## Resumen

Kitten + Qwen3.5-0.8B speech-to-speech es un proyecto comunitario publicado por RaccedAI que empaqueta un asistente de voz completo capaz de ejecutarse íntegramente en un portátil. No se trata de un modelo único de voz a voz entrenado de extremo a extremo, sino de una cascada de modelos existentes encadenados mediante código propio: un sistema de reconocimiento automático del habla (Kitten ASR Small Enhanced), un modelo de lenguaje (Qwen3.5-0.8B en cuantización Q4_K_M servido con llama.cpp), un sintetizador de voz (KittenTTS 2 nano) y un detector de fin de turno (Smart Turn v3.2), complementados por Silero VAD. El repositorio incluye todos los pesos (unos 2,2 GB) y el código que los orquesta.

El modelo de lenguaje central tiene 772.845.888 parámetros reales según los safetensors publicados, una ventana de contexto no especificada en la información disponible y licencia Apache-2.0. El conjunto está pensado para conversación de voz de baja latencia en inglés, con una arquitectura de turnos que prioriza la respuesta temprana: tras 0,2 segundos de silencio se transcribe y se prepara la respuesta en segundo plano, de modo que la latencia percibida desde el final del habla hasta el primer audio de respuesta es de aproximadamente 1,18 segundos de mediana en un Apple M1 Pro.

Su relevancia actual radica en demostrar que un pipeline de voz a voz totalmente local, sin dependencia de servicios en la nube, es viable en hardware de consumo con latencias conversacionales aceptables. Es un proyecto no oficial, no afiliado a KittenML, Alibaba/Qwen, bartowski ni Daily, y está probado únicamente en macOS con Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cascada de modelos: ASR (Kitten ASR Small Enhanced) + LLM (Qwen3.5-0.8B, transformer denso) + TTS (KittenTTS 2 nano) + detector de turno (Smart Turn v3.2) + VAD (Silero) |
| Parámetros totales | 772.845.888 (modelo de lenguaje; el pipeline completo incluye además ~780M del ASR y el TTS) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF) para el LLM; ASR en precisión media (half precision en GPU Apple); TTS sin cuantización especificada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (conjunto); Smart Turn v3.2 bajo BSD-2-Clause; Silero VAD bajo MIT |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El proyecto no entrena un modelo nuevo, sino que compone cuatro componentes preexistentes. El módulo de reconocimiento utiliza Kitten ASR Small Enhanced (780M parámetros, 1,58 GB, Apache-2.0); el módulo de razonamiento y generación emplea Qwen3.5-0.8B en formato GGUF Q4_K_M (580 MB) cuantizado por bartowski y servido mediante llama.cpp; la síntesis de voz corre a cargo de KittenTTS 2 nano en inglés (29 MB, Apache-2.0); y la detección de fin de turno usa Smart Turn v3.2 (8,7 MB, ONNX, BSD-2-Clause). Silero VAD se instala como paquete pip bajo licencia MIT. El archivo `config.json` registra el repositorio y la revisión de origen de cada archivo incluido.

La innovación técnica no reside en el entrenamiento sino en la lógica de turnos y streaming. El sistema arranca la transcripción y la preparación de la respuesta tras 0,2 segundos de silencio; si el usuario sigue hablando, ese intento se descarta. Smart Turn decide si el turno ha terminado según cómo suene el final: 0,8 segundos de silencio cierran un turno que suena completo y 2 segundos uno que no lo parece. La respuesta de voz comienza con la primera cláusula (puede cortar en una coma) y las frases posteriores se sintetizan a medida que el LLM las escribe, en un flujo de audio continuo. Existe un modo de interrupción (`--headphones`) en el que medio segundo de habla del usuario detiene la respuesta, y un modo experimental `--aec` con cancelación de eco WebRTC para altavoces. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni el uso de RLHF o DPO, ya que el autor no entrena modelos en este repositorio.

## Capacidades

- Reconocimiento automático del habla en inglés mediante Kitten ASR Small Enhanced.
- Generación de respuestas conversacionales breves con Qwen3.5-0.8B.
- Síntesis de voz en inglés con KittenTTS 2 nano.
- Detección inteligente de fin de turno con Smart Turn v3.2, que distingue pausas internas de finalizaciones reales.
- Detección de actividad de voz con Silero VAD.
- Entrada por micrófono o por texto tecleado (modo de una sola línea).
- Interrupción de la respuesta por parte del usuario en modo auriculares.
- Cancelación de eco experimental para uso con altavoces (`--aec`).
- Ejecución totalmente local sin llamadas a servicios externos.
- Procesamiento de un turno desde un archivo de audio pregrabado sin necesidad de micrófono.
- Streaming de la respuesta por cláusulas para reducir la latencia percibida.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio de entrada más allá del habla ni modo de razonamiento extendido.

## Casos de uso

- Asistente de voz personal en el portátil: el pipeline completo se ejecuta en local con un comando (`bash run.sh`), permitiendo conversaciones habladas sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de interfaces conversacionales: los desarrolladores pueden probar la lógica de turnos, la latencia y la interrupción con `bash run.sh samples/question.wav reply.wav` sin necesidad de micrófono, acelerando la iteración sobre el diseño de la experiencia.
- Evaluación de latencia conversacional: el script `bench/bench_latency.py` permite medir la latencia extremo a extremo con siete repeticiones, útil para comparar configuraciones de hardware o ajustes de lógica de turnos.
- Demostraciones de asistentes de voz en ferias o entornos educativos: al ejecutarse en un portátil Apple Silicon sin conexión, se puede mostrar un asistente de voz funcional en contextos con conectividad limitada.
- Integración en aplicaciones Python: la clase `S2S` expone un método `reply()` que acepta audio o texto y devuelve fragmentos de audio, lo que permite incorporar el pipeline en scripts o servicios propios.
- Investigación sobre detección de fin de turno: el uso combinado de Smart Turn y Silero VAD con umbrales configurables (0,8 s y 2 s) sirve como banco de pruebas para estudiar el compromiso entre responder rápido y no interrumpir al usuario.
- Asistente de voz para tareas domésticas sencillas: el ejemplo de la model card (qué empacar para la playa, qué cocinar esta noche) ilustra respuestas breves y prácticas adecuadas para consultas cotidianas con un modelo de 0,8B.

## Benchmarks y rendimiento

La model card incluye mediciones de latencia realizadas en un Apple M1 Pro con 32 GB en diciembre de 2026, con siete ejecuciones por fila:

| Desde el final del habla hasta el primer audio de respuesta | Mediana | Rango |
|---|---|---|
| Endpoint fijo de 0,7 s y luego empezar (lógica anterior) | 1,72 s | 1,60–1,85 s |
| Adelanto tras 0,2 s, primera frase completa | 1,28 s | 1,10–1,41 s |
| Adelanto, primer fragmento puede cortar en coma (por defecto) | 1,18 s | 1,04–1,36 s |

Con una pausa de 1,2 s en mitad de una pregunta, la lógica de endpoint fijo respondió solo a la primera mitad y en la mayoría de ejecuciones empezó a hablar antes de que el hablante terminara (mediana de 0,56 s de adelanto). La lógica actual esperó y respondió a la pregunta completa 2,0 s después de que terminara, ya que Smart Turn juzgó el clip inacabado y esperó los 2 s completos.

Desglose por etapa: el ASR tarda unos 0,65 s para el clip de muestra de 3,7 s (GPU Apple, media precisión); el LLM escribe unos 120 tokens por segundo; la voz necesita 0,15 s para una apertura de seis palabras y 0,35 s para una frase de 25 palabras; Smart Turn tarda 17 ms.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el LLM en Q4_K_M ocupa 580 MB; el ASR ocupa 1,58 GB; el TTS 29 MB; Smart Turn 8,7 MB. El pipeline completo cabe holgadamente en 8 GB de memoria unificada o VRAM.
- GPU recomendadas: probado únicamente en Apple Silicon macOS (M1 Pro con 32 GB). No hay validación documentada en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, por el tamaño reducido de todos los componentes, aunque la compatibilidad probada se limita a Apple Silicon.
- Opciones de despliegue: llama.cpp para el LLM (servidor iniciado por `run.sh` o mediante la variable `S2S_LLM`); los botones de "Use this model" de llama.cpp, Ollama o LM Studio solo ejecutan el modelo de texto, no el pipeline de voz. El ASR y el TTS se ejecutan mediante el código incluido en el repositorio.
- Latencia y throughput: 1,18 s de mediana hasta el primer audio de respuesta en M1 Pro; 120 tokens/s de generación del LLM; 0,65 s de ASR para un clip de 3,7 s; 17 ms de Smart Turn.
- Dependencias: requiere `uv` para gestionar el entorno virtual y llama.cpp instalado (por ejemplo, `brew install llama.cpp`).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitten + Qwen3.5-0.8B speech-to-speech | Cascada ASR + LLM + TTS + turn detection | 772M (LLM) + ~780M (ASR) | No disponible | Apache-2.0 (BSD-2-Clause y MIT en componentes) | Hugging Face |
| KittenML/kitten-asr-tiny | ASR | No disponible | No disponible | Sin licencia declarada para los pesos | Hugging Face |
| KittenML/kitten-tts-2 | TTS | 1,7B | No aplica | Restrictiva | Hugging Face |

La model card menciona dos modelos medidos pero no incluidos: `KittenML/kitten-asr-tiny`, más rápido (0,48 s frente a 0,65 s en el mismo tipo de clip) pero sin licencia declarada para los pesos, y `KittenML/kitten-tts-2` (1,7B), que solo alcanzó 2× tiempo real en este hardware y tiene licencia restrictiva. No se dispone de información sobre otros pipelines de voz a voz comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe documentado.
- Probado exclusivamente en Apple Silicon macOS; no hay validación en Linux, Windows, GPU NVIDIA ni otros entornos.
- El modo `--aec` es experimental y puede presentar problemas de cancelación de eco imperfecta.
- El LLM de 0,8B tiene capacidad limitada de razonamiento y conocimiento factual, con riesgo de alucinación en consultas complejas.
- La lógica de turnos puede responder antes de que el usuario termine si este hace pausas que Smart Turn interpreta como finalizaciones (0,8 s de silencio en turnos que suenan completos).
- La interrupción con `--headphones` depende de que el usuario lleve auriculares; en altavoces requiere el modo experimental `--aec`.
- El proyecto es no oficial y no está afiliado ni respaldado por KittenML, Alibaba/Qwen, bartowski ni Daily.
- Los botones de "Use this model" de la plataforma solo ejecutan el modelo de texto, no el pipeline de voz completo.
- La licencia Apache-2.0 del conjunto convive con BSD-2-Clause (Smart Turn) y MIT (Silero VAD); el uso comercial debe respetar cada licencia de componente.
- No se documentan sesgos específicos del modelo, pero al ser un pipeline sobre Qwen3.5-0.8B y Kitten ASR/TTS, hereda los sesgos de esos modelos base.
- No se dispone de información sobre la longitud de contexto del LLM ni sobre límites de duración de audio para el ASR.

## Enlaces

- Repositorio del proyecto: https://huggingface.co/RaccedAI/kitten-qwen3.5-0.8b-s2s
- Kitten ASR Small Enhanced: https://huggingface.co/KittenML/kitten-asr-small-enhanced
- Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- KittenTTS 2 nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- Smart Turn v3.2: https://huggingface.co/pipecat-ai/smart-turn-v3
- Kitten ASR Tiny (mencionado, no incluido): https://huggingface.co/KittenML/kitten-asr-tiny
- KittenTTS 2 (mencionado, no incluido): https://huggingface.co/KittenML/kitten-tts-2
- Documentación de uv: https://docs.astral.sh/uv/
