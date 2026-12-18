# rishikksh20/olmicro-audio-tts

## Resumen

OLMicro Audio TTS es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario de Hugging Face rishikksh20, que adapta el modelo de lenguaje OLMicro 450M de Ai2 (Allen Institute for AI) al dominio del audio mediante ajuste fino. El proyecto se presenta como una prueba de concepto de investigación entrenada íntegramente en una única GPU RTX 4060 con 8 GB de VRAM, lo que lo convierte en un caso interesante de adaptación de un modelo de lenguaje de tamaño medio a una modalidad distinta con un presupuesto de cómputo y datos muy reducido.

El modelo genera voz mono a 24 kHz y utiliza el códec de audio Mimi de Kyutai (8 codebooks, 12,5 frames por segundo) para representar el audio como tokens discretos, más un codificador de hablante ECAPA-TDNN de SpeechBrain que extrae embeddings de 192 dimensiones para condicionar la voz. El checkpoint publicado (`tts_adapt`, paso 78.918) tiene 477.129.408 parámetros y una ventana de contexto de entrenamiento de 2.048 posiciones.

Su relevancia radica en demostrar que es viable adaptar un backbone de lenguaje con atención lineal híbrida (Gated DeltaNet más atención completa) a la síntesis de voz en hardware de consumo, y en publicar el proceso completo (datos, código de inferencia, ejemplos de audio y guía de fine-tuning) como material de investigación reproducible. El entrenamiento sigue en curso y el propio autor advierte de que la calidad de primera pasada es variable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje OLMicro 450M (Gated DeltaNet con atención lineal + atención completa) adaptado a TTS; decodificador de audio Mimi (8 codebooks, 12,5 frames/s) y codificador de hablante ECAPA-TDNN |
| Parámetros totales | 477.129.408 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 posiciones (contexto de entrenamiento) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,9 GB) |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Modelo base | allenai/olmicro-450m-base |
| Checkpoint | `tts_adapt`, paso 78.918 |
| Librería | transformers (código personalizado, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo parte de OLMicro 450M de Ai2, un transformer híbrido que combina capas de Gated DeltaNet (atención lineal con estado recurrente) con capas de atención completa. Sobre ese backbone se añade una cabeza de predicción de tokens de audio: el códec Mimi de Kyutai codifica la voz de referencia en ocho índices de codebook por frame a 12,5 frames por segundo, y el modelo predice esos frames a partir del texto y, opcionalmente, de un embedding de hablante de 192 dimensiones extraído con SpeechBrain ECAPA-TDNN. La decodificación convierte los frames predichos en forma de onda mediante el decodificador de Mimi.

El entrenamiento se realizó con un presupuesto muy limitado: una RTX 4060 de 8 GB y dos conjuntos de datos, LibriTTS-R (`mythicinfinity/libritts_r`) y HiFiTTS-2 (`humanify/HiFiTTS-2-1k-hour`), con 343.740 filas de entrenamiento de HiFiTTS-2 verificadas según la model card. El contexto de entrenamiento es de 2.048 posiciones. La model card menciona tres modos de decodificación —normal, especulativa y "repetition-aware sampling" (RAS)—, lo que indica que se implementó decodificación especulativa para acelerar la generación autorregresiva de frames de audio. El proyecto incluye una caché de inferencia y compatibilidad con llama, según los enlaces de la model card.

## Capacidades

- Síntesis de voz en inglés a 24 kHz mono a partir de texto.
- Condicionamiento de voz completo (modo `F`, por defecto): usa una grabación de referencia y su transcripción para clonar la voz del hablante.
- Modo sin condicionamiento (`mode="U"`): genera voz a partir de texto solo, sin referencia de hablante.
- Extracción de embedding de hablante con ECAPA-TDNN para condicionar el timbre.
- Tres estrategias de decodificación: normal, especulativa y repetition-aware sampling (RAS), orientada a mitigar repeticiones en la generación.
- Generación determinista mediante semilla (`seed`).
- Interfaz Python (`model.generate` / `model.synthesize`) y línea de comandos.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de la referencia de voz, ni razonamiento multi-paso.

## Casos de uso

- Investigación en adaptación multimodal de LLMs: el modelo sirve como referencia reproducible para estudiar cómo adaptar un backbone de lenguaje con atención lineal a la síntesis de voz con presupuesto de cómputo reducido, gracias a que el autor publica datos, checkpoint, código y guía de fine-tuning.
- Clonación de voz para prototipos: el modo de condicionamiento completo (`F`) permite generar locuciones con el timbre de un hablante de referencia a partir de un WAV y su transcripción, útil para experimentos de personalización de voz en entornos de laboratorio.
- Generación de audio para pruebas de accesibilidad: el modo `U` permite producir locuciones en inglés sin referencia para validar pipelines de lectura de texto a voz en aplicaciones de accesibilidad antes de integrar un sistema comercial.
- Evaluación de decodificación especulativa en modelos autorregresivos de audio: los ejemplos publicados comparan normal, especulativa y RAS sobre las mismas frases, lo que facilita medir el efecto de cada estrategia en latencia y calidad.
- Fine-tuning sobre corpus propios: la guía `TRAINING.md` y el hecho de que el modelo quepa en 8 GB de VRAM permiten reentrenar o ajustar el modelo en una GPU de consumo con datasets de voz propios en inglés.
- Docencia y formación en TTS: al ser un proyecto de código abierto con licencia Apache 2.0, ejemplos de audio y manifest detallado, es adecuado para cursos y talleres sobre síntesis de voz y modelos de lenguaje aplicados a audio.
- Integración en pipelines de investigación con `transformers`: el modelo se carga con `AutoModel` y `AutoTokenizer` (con `trust_remote_code`), lo que facilita su uso dentro de entornos de experimentación existentes basados en la librería de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye ejemplos de audio cualitativos (doce muestras con la misma referencia de 3,77 segundos) y advierte de que son tomas seleccionadas de múltiples intentos, no una evaluación sistemática. No hay métricas objetivas como MOS, WER ni comparativas numéricas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: el proyecto se entrenó en una RTX 4060 de 8 GB; el checkpoint tiene 477 millones de parámetros (unos 1,9 GB en fp32, aproximadamente 1 GB en fp16/bf16), por lo que la inferencia cabe holgadamente en GPUs de consumo. No se publica una cifra exacta de VRAM de inferencia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para entrenamiento o fine-tuning (el autor usó RTX 4060); para inferencia basta con una GPU de consumo moderna o incluso CPU, ya que la model card incluye un quickstart específico para CPU.
- Cabe en GPU de consumo: sí, en RTX 4060 y superiores; el quickstart oficial está pensado para CPU con PyTorch 2.11 y torchaudio 2.11.
- Opciones de despliegue: `transformers` 5.15.1 con `trust_remote_code=True`, SpeechBrain 1.1.2, soundfile y scipy; el modelo descarga automáticamente el códec Mimi de Kyutai y el codificador ECAPA-TDNN de SpeechBrain. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona decodificación especulativa y una caché de inferencia, pero no publica cifras de latencia ni de frames por segundo.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia estructural, el modelo se apoya en dos componentes externos bien conocidos: el backbone `allenai/olmicro-450m-base` (modelo de lenguaje de 450M parámetros de Ai2) y el códec `kyutai/mimi` de Kyutai. No hay datos de rendimiento que permitan compararlo con otros sistemas TTS de código abierto como XTTS, Bark o Kokoro.

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| rishikksh20/olmicro-audio-tts | 477.129.408 | 2.048 posiciones | Apache 2.0 | Checkpoint de investigación, entrenamiento en curso |
| allenai/olmicro-450m-base | ~450M | No disponible | No disponible | Modelo base de lenguaje (no TTS) |
| kyutai/mimi | No disponible | No disponible | No disponible | Códec de audio usado como componente |

## Limitaciones y advertencias

- Es un proyecto de investigación en curso ("Training On-going"): el autor advierte explícitamente de que la calidad de primera pasada varía y que los ejemplos publicados son tomas seleccionadas de múltiples intentos.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La ventana de contexto de entrenamiento es de 2.048 posiciones, lo que limita la longitud de las locuciones generadas en una sola pasada.
- El prompt WAV de referencia es una reconstrucción de Mimi; recodificarlo puede producir códigos distintos, lo que introduce variabilidad en la clonación de voz.
- En las pruebas de escucha se observaron errores de normalización de texto (por ejemplo, "one hundred" deletreado) y segmentaciones de palabras en unidades más pequeñas del tokenizador.
- Requiere `trust_remote_code=True` y código personalizado de Transformers; el autor recomienda revisar `modeling_olmicro_audio.py` antes de habilitarlo.
- Depende de versiones concretas de librerías (transformers 5.15.1, speechbrain 1.1.2, torch 2.11.0) y de fijar una revisión del Hub para reproducir resultados.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un checkpoint de investigación sin evaluación sistemática de calidad, no es recomendable para producción sin validación propia.
- Riesgo de alucinación y artefactos de audio: no hay métricas objetivas publicadas que cuantifiquen la fidelidad de la síntesis.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que refleja su carácter experimental y su escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishikksh20/olmicro-audio-tts
- Modelo base OLMicro 450M: https://huggingface.co/allenai/olmicro-450m-base
- Códec Mimi de Kyutai: https://huggingface.co/kyutai/mimi
- Codificador de hablante ECAPA-TDNN: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- Dataset LibriTTS-R: https://huggingface.co/datasets/mythicinfinity/libritts_r
- Dataset HiFiTTS-2: https://huggingface.co/datasets/humanify/HiFiTTS-2-1k-hour
- Audio de referencia: https://huggingface.co/rishikksh20/olmicro-audio-tts/resolve/main/samples/reference.wav
- Implementación del modelo: `modeling_olmicro_audio.py` (en el repositorio del modelo)
- Guía de fine-tuning: `TRAINING.md` (en el repositorio del modelo)
- Manifiesto de ejemplos: `samples/manifest.json` (en el repositorio del modelo)
