# OpenExplorer/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B en Horizon Matrix6P es una implementación optimizada del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B, desarrollada por OpenExplorer para ejecutarse en la plataforma de borde Horizon Matrix6P (J6P / `nash-p`) de Horizon Robotics. El modelo base, Qwen/Qwen3-ASR-1.7B, combina un codificador de audio Whisper-Mel de 24 capas (`d_model=1024`) con un decodificador de texto Qwen3-1.7B de 28 capas con atención GQA (`16Q/8KV`, `head_dim=128`), mRoPE tridimensional y un vocabulario de 151.936 tokens.

El problema que resuelve esta variante es la inferencia de ASR multilingüe de alta calidad directamente en hardware de automoción y borde con recursos limitados, sin depender de GPU ni de la nube. OpenExplorer proporciona dos variantes cuantizadas para BPU: W8A8 (cuantización de pesos y activaciones a int8, descrita como sin pérdida de precisión) y W4A8 híbrida (pesos de 4 bits y activaciones de 8 bits, orientada a máximo rendimiento), junto con un servidor compatible con la API de OpenAI y un runner C++17 persistente.

Es relevante ahora porque demuestra que un modelo ASR de 1,7 mil millones de parámetros con soporte para nueve idiomas puede ejecutarse en un SoC de borde con latencias de decodificación de 14 a 19 ms por token y factores de tiempo real (RTF) inferiores a 0,08 en audio largo, lo que habilita casos de uso en vehículos, dispositivos empotrados y sistemas industriales donde la privacidad y la latencia determinan la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: Whisper-Mel de 24 capas (`d_model=1024`) + Qwen3-1.7B GQA de 28 capas (`hidden=2048`, `16Q/8KV`, `head_dim=128`, 3D mRoPE) |
| Parametros totales | 1,7 mil millones (según denominación del modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (según el nombre del paquete `chunk_256_cache_4096`); ventana de audio procesada por fragmentos de 256 |
| Tipos de cuantizacion | W8A8 (int8 pesos y activaciones, KV int8) y W4A8 híbrida (pesos 4 bits, activaciones 8 bits) |
| Idiomas soportados | zh, en, ja, ko, de, es, fr, it, ru (9 idiomas) |
| Licencia | `other` — licencia personalizada `openexplorer-llm` (archivo LICENSE en el repositorio) |
| Formato de pesos | BPU HBM propietario (`.hbm`), embeddings FP16 en `.bin`, tokenizer HF (`tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder propia de los modelos ASR basados en Whisper pero con decodificador de tipo LLM. El codificador de audio es un Whisper-Mel de 24 capas con dimensión de modelo de 1024 y un banco de filtros Mel de 128×201 (`mel_filters_128x201.f32.bin`). El decodificador es un transformer Qwen3-1.7B de 28 capas con atención por grupos (16 cabezas de consulta y 8 de clave/valor, `head_dim=128`), `hidden_size=2048`, posición rotatoria multidimensional (3D mRoPE) y un vocabulario de 151.936 tokens.

La variante de OpenExplorer no reentrena el modelo base: parte de Qwen/Qwen3-ASR-1.7B y lo compila y cuantiza para la BPU del SoC Horizon Matrix6P (arquitectura `nash-p`). El paquete W4A8 fusiona cuatro grafos (`audio`, `prefill`, `decode`, `decode_w4`) con pesos compartidos en un único HBM de 2,81 GiB, mientras que el paquete W8A8 independiente contiene tres grafos en 2,03 GiB. El runner C++17 incluye remuestreo WAV a 16 kHz, frontend STFT+Mel de Whisper, caché KV deslizante de copia cero y decodificación BPE. No se dispone de información sobre el conjunto de datos de entrenamiento original, el número de tokens ni si se aplicó RLHF o DPO al modelo base.

## Capacidades

- Reconocimiento automático del habla multilingüe en nueve idiomas (zh, en, ja, ko, de, es, fr, it, ru).
- Transcripción de audio de formato WAV a 16 kHz, con remuestreo interno en el runner.
- Procesamiento de audio largo mediante fragmentación en ventanas de 256 y caché KV de 4096 tokens (se han probado clips de hasta 60 segundos).
- Servidor compatible con la API de OpenAI: `/v1/chat/completions` con entrada `input_audio` en Base64 y `/v1/audio/transcriptions` estilo Whisper, con cambio de variante (W8A8/W4A8) sin reinicio.
- Interfaz web de telemetría en tiempo real para medir RTF y velocidad de decodificación.
- Ejecución en doble variante (precisión W8A8 y吞吐 W4A8) desde un único proceso residente.
- Invocación directa del binario `qwen3_asr_j6p_4c_runner` para integración en sistemas empotrados.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento; el modelo es específico de ASR.

## Casos de uso

- Transcripción en vehículos y sistemas de automoción: el modelo se ejecuta en la BPU del SoC Horizon Matrix6P con RTF de 0,048 a 0,064 en audio largo, lo que permite transcribir comandos de voz y notas de forma local sin conexión a la nube.
- Asistentes de voz empotrados con privacidad: al procesar el audio íntegramente en el dispositivo, los datos no salen del vehículo o del equipo industrial, cumpliendo requisitos de privacidad de audio.
- Subtitulado y actas de reuniones multilingües: con soporte para nueve idiomas y un decodificador de 1,7B, puede transcribir reuniones en chino, inglés, japonés, coreano o idiomas europeos en un único modelo.
- Integración en pipelines existentes mediante la API de OpenAI: el servidor `/v1/audio/transcriptions` permite sustituir llamadas a Whisper en la nube por transcripción local cambiando únicamente la URL base.
- Telemetría y control de calidad en entornos industriales: la variante W4A8 ofrece una velocidad de decodificación de 69,5 tokens por segundo, adecuada para transcribir avisos y comandos en tiempo real en líneas de producción.
- Evaluación de sistemas en borde con presupuesto de memoria restringido: los paquetes HBM de 2,03 y 2,81 GiB caben en la memoria del SoC, lo que permite desplegar ASR junto con otras tareas de percepción en el mismo dispositivo.

## Benchmarks y rendimiento

La model card proporciona datos de latencia y RTF medidos en la placa Matrix6P, así como una evaluación de correctitud en LibriSpeech `test-clean` (20 frases, 441 palabras) comparando el modelo BF16 original de Hugging Face con las variantes W8A8 y W4A8. No se publican resultados de benchmarks estándar como MMLU, WER global o GSM8K en la información disponible.

| Medición | W8A8 (lossless) | W4A8 (híbrida) |
|---|---|---|
| Audio 0,6 s: tiempo (RTF) | 165,40 ms (0,276) | 132,95 ms (0,222) |
| Audio 1,25 s en chino: tiempo (RTF) | 180,85 ms (0,145) | 147,83 ms (0,119) |
| Audio 7,3 s en inglés: tiempo (RTF) | 530,38 ms (0,0727) | 409,48 ms (0,0561) |
| Audio 60 s en inglés: tiempo (RTF) | 3.859,91 ms (0,0643) | 2.875,86 ms (0,0479) |
| Velocidad de decodificación | 52,4 tok/s (19,08 ms/tok) | 69,5 tok/s (14,38 ms/tok) |
| LibriSpeech 20 frases: media (RTF agregado) | 623,41 ms (0,0758) | 491,10 ms (0,0597) |

La comparación de correctitud en LibriSpeech entre el modelo BF16 original de Hugging Face y las variantes del dispositivo aparece en la model card, pero el contenido disponible se corta antes de mostrar los valores numéricos, por lo que no se pueden reproducir aquí.

## Requisitos de hardware

- Hardware objetivo: SoC Horizon Matrix6P (J6P / `nash-p`) con BPU; los paquetes HBM están compilados específicamente para esta arquitectura.
- Memoria del dispositivo: el HBM dual W4A8+W8A8 ocupa 2,81 GiB y el W8A8 independiente 2,03 GiB; los embeddings FP16 compartidos ocupan 593,5 MiB y las librerías 91,6 MiB.
- GPU de escritorio o servidor: no aplica, ya que los pesos están en formato HBM de BPU; para ejecutar el modelo base original en GPU será necesario usar el repositorio Qwen/Qwen3-ASR-1.7B.
- Opciones de despliegue: runner C++17 persistente (`qwen3_asr_j6p_4c_runner`), servidor OpenAI-compatible en Python (solo biblioteca estándar, Python ≥ 3.10) y modo de servicio remoto desde un host x86 por SSH sin contraseña.
- Contenedores y frameworks convencionales (vLLM, llama.cpp, Ollama, TGI): no disponibles en la información proporcionada para esta variante.
- Recompilación del motor: `CXX=aarch64-none-linux-gnu-g++ bash runner/build.sh` con el juego de cabeceras UCP/DNN incluido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Qwen3-ASR-1.7B (OpenExplorer, Matrix6P) | 1,7B | 4096 tokens, ventanas de audio de 256 | `openexplorer-llm` | SoC Horizon Matrix6P (BPU) |
| Qwen/Qwen3-ASR-1.7B (modelo base) | 1,7B | no disponible en la información proporcionada | no disponible en la información proporcionada | GPU/CPU genérica |
| Otros modelos ASR de borde | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de otros sistemas ASR comparables en la información proporcionada, por lo que no se puede establecer una comparativa de precisión o WER frente a alternativas.

## Limitaciones y advertencias

- La licencia `openexplorer-llm` es personalizada; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial o redistribución.
- Los pesos en formato HBM están compilados exclusivamente para la BPU Horizon Matrix6P; no son portables a GPU, CPU ni a otras generaciones de SoC sin recompilación.
- El modelo está orientado únicamente a ASR y no ofrece capacidades de razonamiento general, tool calling ni agentes.
- La evaluación de correctitud se limita a 20 frases de LibriSpeech `test-clean` (441 palabras); no hay métricas de WER sobre otros idiomas ni sobre audio con ruido.
- La ventana de audio procesada es de 256 muestras por fragmento y la caché KV de 4096 tokens, lo que puede limitar la transcripción de audios extremadamente largos sin estrategias de segmentación adicionales.
- Como todo modelo ASR, existe riesgo de transcripciones erróneas en acentos, dialectos, nombres propios y audio degradado; se recomienda validación con datos propios en producción.
- No se dispone de información sobre sesgos específicos del modelo base ni sobre su conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/OpenExplorer/Qwen3-ASR-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
