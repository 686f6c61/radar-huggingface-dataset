# quacklater/kokoro-82m-coreml

## Resumen

Kokoro-82M CoreML es la conversión a Apple Core ML del modelo de síntesis de voz Kokoro-82M desarrollado originalmente por hexgrad. Esta ficha concreta, publicada por el usuario quacklater, es un espejo (mirror) del repositorio FluidInference/kokoro-82m-coreml, que contiene las conversiones Core ML de Kokoro-82M (inglés y japonés) y Kokoro-82M-v1.1-zh (mandarín). El objetivo es permitir inferencia de texto a voz totalmente local en dispositivos Apple, aprovechando el Neural Engine y la GPU mediante el runtime FluidAudio.

El modelo base Kokoro-82M es un modelo TTS compacto de aproximadamente 82 millones de parámetros, conocido por ofrecer una calidad de voz competitiva con un coste computacional muy reducido. Esta versión Core ML añade optimizaciones específicas para Apple Silicon, incluyendo una variante ANE v3 que enruta distintas partes de la red (Albert, PostAlbert, Alignment, Prosody, decoder y generador) a políticas de cómputo híbridas entre CPU, GPU y Neural Engine.

La relevancia actual radica en la posibilidad de ejecutar TTS de calidad en dispositivos de consumo Apple (macOS 15 / iOS 18 en adelante) sin depender de la nube, con latencias medidas en decenas de milisegundos en un M5 Pro. El repositorio ocupa 3,1 GB e incluye múltiples variantes de modelos, voces y cachés de lexicón.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal TTS (Kokoro-82M) convertida a Core ML; incluye subredes Albert, PostAlbert, Alignment, Prosody, decoder, generador y vocoder |
| Parametros totales | 82M (modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | Conversión Core ML con precisión fp32 y fp16 según componente; no se documentan cuantizaciones int8/int4 |
| Idiomas soportados | en, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlmodelc, .mlpackage); cachés JSON de lexicón |

## Arquitectura y entrenamiento

El modelo subyacente Kokoro-82M es una red neuronal de síntesis de voz de 82 millones de parámetros entrenada por hexgrad. La conversión Core ML descompone el pipeline en varias subredes ejecutables de forma independiente: Albert y PostAlbert (codificación textual), Alignment, Prosody (predicción de F0 y duración), un decoder enmascarado, un generador rápido y un vocoder de respaldo, además de procesamiento DSP nativo y STFT en CPU/Accelerate. La variante ANE v3 introduce buckets fijos para Albert y el decoder, DSP nativo y un generador adaptado a GPU.

El enrutamiento de cómputo es híbrido: Albert, PostAlbert, Alignment, Prosody y el decoder enmascarado solicitan `.cpuAndNeuralEngine`; el generador rápido solicita `.cpuAndGPU`; el vocoder de respaldo usa CPU+ANE y Noise/Tail CPU+GPU. Core ML decide la colocación real dentro de cada política. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF/DPO. Las actualizaciones recientes corrigen problemas de precisión fp16 en chips con SME (A19 Pro, A20, M5) adoptando fp32 en vocoder y prosodia.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, japonés y mandarín.
- Soporte de voces nativas y voces de variante por idioma a través del SDK FluidAudio.
- Ejecución totalmente local en dispositivos Apple (macOS 15 / iOS 18 en adelante).
- Enrutamiento híbrido CPU/GPU/Neural Engine para minimizar latencia.
- Procesamiento DSP nativo y STFT en CPU/Accelerate.
- Integración mediante `KokoroAneManager` con selección de variante (`.japanese`, `.mandarin`) y versión (`.v3`, `.legacy`).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones iOS/macOS: integración del SDK FluidAudio para convertir texto de la interfaz en audio local, sin llamadas a red, aprovechando la latencia de decenas de milisegundos en Apple Silicon.
- Audiolibros y contenido largo: uso del pipeline completo con prosodia fp32 corregida para evitar artefactos robóticos en el inicio de utterances largas.
- Asistentes de accesibilidad: síntesis de voz en tiempo real para usuarios con discapacidad visual, con soporte multilingüe (inglés, japonés, mandarín) en el mismo dispositivo.
- Aprendizaje de idiomas: generación de pronunciaciones en inglés, japonés y mandarín con voces nativas y lexicones específicos (incluido lexicón británico `gb_lexicon_cache.json`).
- Notificaciones y avisos del sistema: TTS de baja latencia para mensajes cortos en apps de mensajería o navegación, donde el coste de red es inaceptable.
- Prototipado de interfaces conversacionales: uso del modelo como componente TTS en pipelines de agentes de voz locales, combinado con ASR y LLM en el mismo dispositivo.
- Contenido bajo demanda en apps de terceros: al ser Apache-2.0, permite redistribución dentro de aplicaciones comerciales con atribución adecuada.

## Benchmarks y rendimiento

La model card proporciona mediciones de latencia del SDK híbrido en Apple M5 Pro (24 GiB, macOS 27.0), mediana de cinco llamadas tras dos warmups, sobre una entrada de demostración por idioma:

| Política | Inglés | Japonés | Mandarín |
|---|---:|---:|---:|
| Híbrido actual | 49,45 ms | 35,85 ms | 53,97 ms |
| CPU+ANE en todo | 511,40 ms | 474,45 ms | 584,19 ms |
| `.all` en todo | SIGABRT | SIGABRT | SIGABRT |
| CPU+GPU en todo | SIGABRT | SIGABRT | SIGABRT |

Las duraciones de salida fueron 3,350 / 3,050 / 3,675 segundos respectivamente. El temporizador cubre tokens y estilo preparados hasta PCM completo, excluyendo procesamiento de texto, carga y E/S de WAV. Son comprobaciones exploratorias locales, no resultados de corpus ni multi-dispositivo. No se han publicado resultados de benchmarks estándar (MOS, MCD, WER) en la información disponible.

## Requisitos de hardware

- VRAM/espacio: repositorio de 3,1 GB; el modelo base tiene 82M de parámetros, por lo que el peso en memoria es reducido.
- GPU recomendadas: Apple Silicon con Neural Engine (M-series); el SDK requiere macOS 15 / iOS 18 o superior.
- Cabe en hardware de consumo Apple: sí, en equipos M-series; la inferencia física en iOS permanece "no validada" según la model card.
- Opciones de despliegue: SDK FluidAudio v0.17.6 mediante `KokoroAneManager`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a Core ML/TTS).
- Latencia: 35–54 ms en M5 Pro con enrutamiento híbrido; 474–584 ms con CPU+ANE en todo; `.all` y CPU+GPU abortan con `GPURNNOps: JIT not supported` durante Prosody.
- Throughput: no disponible de forma agregada; las cifras son por utterance individual.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Contexto/notas |
|---|---|---|---|---|---|
| Kokoro-82M CoreML (este) | 82M | en, ja, zh | Core ML | Apache-2.0 | Optimizado para Apple Silicon; latencias de decenas de ms en M5 Pro |
| hexgrad/Kokoro-82M (original) | 82M | en, ja | PyTorch/safetensors | Apache-2.0 | Modelo base sin conversión Core ML; requiere runtime Python |
| hexgrad/Kokoro-82M-v1.1-zh | 82M | zh | PyTorch/safetensors | Apache-2.0 | Variante específica para mandarín |
| FluidInference/kokoro-82m-coreml | 82M | en, ja, zh | Core ML | Apache-2.0 | Repositorio original del que este es espejo |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo del repositorio FluidInference; los archivos de modelo no se han modificado, solo se añadió un aviso. El crédito corresponde a los autores originales.
- La inferencia física en iOS permanece sin validar según la model card.
- El enrutamiento `.all` y CPU+GPU provocan abortos (`GPURNNOps: JIT not supported`) durante Prosody; solo el híbrido y CPU+ANE son viables.
- Las mediciones son exploratorias, de un solo dispositivo y una sola entrada por idioma; no constituyen un benchmark representativo.
- Solo se soportan inglés, japonés y mandarín; no hay soporte documentado de castellano.
- Riesgo de artefactos en el onset de utterances largas en chips con SME si se usa fp16 (corregido con fp32 en vocoder y prosodia v2).
- No se documentan sesgos específicos del modelo base en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero requiere mantener avisos de atribución a hexgrad y FluidInference.
- El modelo es TTS puro: no realiza razonamiento, tool calling ni generación de texto.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/quacklater/kokoro-82m-coreml
- Repositorio original Core ML: https://huggingface.co/FluidInference/kokoro-82m-coreml
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo base Kokoro-82M-v1.1-zh: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- SDK FluidAudio: https://github.com/FluidInference/FluidAudio
- Documentación TTS KokoroAne: https://github.com/FluidInference/FluidAudio/blob/d7931323eebea4e39874b0d2e75d1b0e90e13084/Documentation/TTS/KokoroAne.md
- Benchmarks FluidAudio: https://github.com/FluidInference/FluidAudio/blob/d7931323eebea4e39874b0d2e75d1b0e90e13084/Documentation/TTS/Benchmarks.md
- Perfilado ANE: https://github.com/FluidInference/FluidAudio/blob/d7931323eebea4e39874b0d2e75d1b0e90e13084/Documentation/ANE_Profiler.md
- Repositorio mobius (conversión): https://github.com/FluidInference/mobius
