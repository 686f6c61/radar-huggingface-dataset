# spashii/SraVaani-1.0-CoreML

## Resumen

SraVaani-1.0-CoreML es la conversión a Core ML del modelo de reconocimiento automático del habla (ASR) SraVaani 1.0, desarrollado por ARTPARK en el Indian Institute of Science (IISc) de Bengaluru. Esta versión, publicada por el usuario spashii, reempaqueta los pesos originales en formato Core ML para ejecutarse de forma nativa en Macs con Apple Silicon, delegando la mayor parte del cómputo del codificador a la Neural Engine. El modelo resuelve la transcripción de voz a texto en 14 idiomas de la India (entre ellos hindi, tamil, telugu, bengalés, maratí y sánscrito) más inglés, un ámbito tradicionalmente desatendido por los sistemas ASR comerciales.

La arquitectura subyacente es FastConformer con decodificación TDT (Token-and-Duration Transducer), un esquema que predice simultáneamente el token y su duración, lo que permite saltos de frames y reduce la latencia frente a los transductores clásicos. El modelo base se entrenó sobre el corpus Vaani de ARTPARK-IISc y se describe en el artículo arXiv:2608.08235. Esta conversión no altera los pesos: reconstruye la red en PyTorch a partir del export ONNX del autor y la convierte con coremltools 9.0 a un ML Program en float16.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar ASR multilingüe indio en hardware de consumo Apple sin depender de la nube, con una licencia MIT permisiva y un tamaño de repositorio de 0,9 GB. Es una pieza de infraestructura para aplicaciones de dictado, subtitulado o transcripción de llamadas en entornos macOS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) + TDT (Token-and-Duration Transducer) con red de predicción LSTM y red conjunta |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 16 s (1.600 frames mel) o 30 s (3.000 frames mel) |
| Tipos de cuantización | float16 (ML Program de 16 bits, precisión publicada por el autor) |
| Idiomas soportados | as, bn, en, gu, hi, kn, ml, mr, ne, or, pa, sa, sd, ta, te (14 idiomas indios + inglés) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlmodelc` compilado): `SraVaaniEncoder.mlmodelc`, `SraVaaniDecoder.mlmodelc`; tokenizer SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma FastConformer-TDT. El codificador FastConformer procesa 128 bandas log-mel calculadas cada 10 ms a partir de audio mono a 16 kHz (FFT de 512 puntos, ventanas Hann periódicas de 25 ms sin centrado, escala mel Slaney de librosa, logaritmo natural con suelo 2^-24 y normalización por clip a media cero y varianza unitaria). El codificador emite un frame de 640 valores cada 80 ms. El decodificador TDT combina una red de predicción LSTM con una red conjunta que produce 5.006 logits: 5.001 tokens (con el token 5000 como blank) más 5 duraciones de 0 a 4 frames, de modo que el modelo decide en cada paso tanto el símbolo como cuántos frames avanzar.

El entrenamiento original corresponde a ARTPARK-IISc sobre los corpus Vaani y Vaani-transcription-part, con resultados completos descritos en Pulikodan et al. (arXiv:2608.08235). Esta conversión no reentrena ni modifica pesos: reconstruye la red en PyTorch tomando cada peso del export ONNX del autor sin cambios y la convierte con coremltools 9.0 y PyTorch 2.7.0. Aproximadamente el 99,6 % del trabajo del codificador se ejecuta en la Neural Engine; el decodificador se configura en CPU. Los scripts y versiones exactas están en el directorio `conversion` del repositorio.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas indios y en inglés: asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, nepalí, oriya, panyabí, sánscrito, sindhi, tamil y telugu.
- Transcripción de audio mono a 16 kHz con ventanas de 16 s o 30 s mediante dos funciones que comparten pesos (`window16` y `window30`).
- Decodificación TDT con predicción conjunta de token y duración, que permite avanzar varios frames por paso.
- Ejecución local en Apple Silicon con aceleración por Neural Engine (codificador) y CPU (decodificador).
- Integración con aplicaciones macOS mediante Core ML y Swift (macOS 15 o posterior).
- No soporta tool calling, function calling, agentes, visión ni audio de entrada más allá de la transcripción; es un modelo puramente ASR.

## Casos de uso

- Dictado por voz en macOS: una aplicación de escritorio puede cargar los `.mlmodelc` y transcribir en tiempo real el audio del micrófono, usando `window16` para baja latencia y `window30` para segmentos más largos; el caso real es la app Dictate, que ya emplea esta build para once idiomas indios.
- Transcripción de llamadas y reuniones: el modelo permite procesar grabaciones de llamadas en hindi, tamil o bengalí localmente, sin enviar audio a servidores, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeo multilingüe: con ventanas de 30 s se pueden generar subtítulos para contenido en idiomas indios, ajustando el padding y el recuento real de frames mediante el parámetro `length`.
- Accesibilidad: conversión de voz a texto para usuarios con discapacidad auditiva en lenguas indias, ejecutándose en el propio Mac sin conexión.
- Investigación lingüística: transcripción de corpus orales en sánscrito, sindhi u oriya, idiomas con pocos recursos ASR, para su posterior análisis.
- Aplicaciones de atención al cliente en la India: transcripción de interacciones telefónicas en varios idiomas para su clasificación y análisis, con la ventaja de la licencia MIT y la ejecución local.
- Prototipado en dispositivos Apple: desarrolladores que necesitan un ASR indio sin GPU dedicada pueden desplegar esta build en un MacBook con Neural Engine y medir el rendimiento con las mismas muestras del autor.

## Benchmarks y rendimiento

Resultados medidos por el autor de la conversión en Apple Silicon con estos archivos Core ML, sobre 30 clips por idioma del conjunto de test FLEURS:

| Idioma | Esta build | Export ONNX del autor (mismos clips) | Model card original (test completo) |
|---|---|---|---|
| Telugu | CER 10,2 / WER 26,3 | CER 10,3 | WER 23,1 |
| Hindi | WER 15,5 | WER 14,4 | WER 10,9 |
| Inglés | WER 18,8 | no medido | WER 14,8 en Vaani |

El propio autor advierte que 30 clips es una muestra pequeña y que diferencias de uno o dos puntos deben interpretarse como ruido. Para el resto de idiomas remite a la model card original.

## Requisitos de hardware

- Ejecución en Macs con Apple Silicon (Neural Engine) y macOS 15 o posterior; el codificador se configura con `.cpuAndNeuralEngine` y el decodificador con `.cpuOnly`.
- Tamaño del repositorio: 0,9 GB, lo que da una idea del peso en disco de los `.mlmodelc` compilados en float16.
- No requiere GPU dedicada; el cómputo principal recae en la Neural Engine (aproximadamente el 99,6 % del codificador).
- No está pensado para CUDA ni para GPUs NVIDIA (A100, H100, RTX 4090); para esos entornos habría que usar el export ONNX o el modelo original de ARTPARK-IISc.
- Opciones de despliegue: Core ML directamente en Swift, o a través de frameworks que lo envuelvan en macOS; no aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo reporta precisión, no tiempos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani-1.0-CoreML (esta ficha) | FastConformer + TDT, Core ML | 14 indios + inglés | 16 s / 30 s de audio | MIT | Hugging Face, macOS |
| SraVaani 1.0 (original, ARTPARK-IISc) | FastConformer + TDT, ONNX | 14 indios + inglés | no disponible en esta información | MIT | Hugging Face |
| Whisper (OpenAI) | Transformer encoder-decoder | multilingüe amplio, cobertura variable en lenguas indias | 30 s | MIT | múltiples formatos |
| Modelos ASR indios comerciales (p. ej. proveedores cloud) | no disponible | variable | variable | propietaria | API en la nube |

La comparación con Whisper es pertinente por categoría (ASR multilingüe) y licencia permisiva, pero no se dispone de cifras comparativas en la información proporcionada; no se inventan datos.

## Limitaciones y advertencias

- La muestra de evaluación es de solo 30 clips por idioma; las diferencias de uno o dos puntos frente al export ONNX deben tratarse como ruido y no como mejora o degradación real.
- El rendimiento en hindi e inglés es peor que el reportado en la model card original con el test completo (WER 15,5 frente a 10,9 en hindi; 18,8 frente a 14,8 en inglés), lo que sugiere que la conversión o la muestra reducida afectan a la precisión.
- Solo funciona en macOS 15 o posterior con Apple Silicon; no es portable a Linux, Windows ni GPUs NVIDIA sin recurrir al modelo original.
- Requiere preprocesado de audio muy específico (FFT de 512 puntos, ventanas Hann de 25 ms sin centrado, escala mel Slaney, normalización por clip); un preprocesado distinto degradará la transcripción.
- Riesgo de alucinación y errores en audio con ruido, acentos no vistos o code-switching entre idiomas; no hay datos publicados sobre sesgos por dialecto o género.
- La licencia MIT permite uso comercial, pero se debe citar el artículo arXiv:2608.08235 y respetar la atribución a ARTPARK-IISc.
- El decodificador se ejecuta en CPU, lo que puede limitar el throughput en comparación con una implementación totalmente acelerada; no se publican cifras de latencia.
- No es un modelo de lenguaje: no genera texto libre, no razona ni soporta agentes; cualquier expectativa en ese sentido es un error de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spashii/SraVaani-1.0-CoreML
- Modelo base original: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Artículo: Pulikodan et al., "SraVaani 1.0: Scaling Inclusive Speech Recognition for Indic Languages", https://arxiv.org/abs/2608.08235
- Scripts de conversión: https://huggingface.co/spashii/SraVaani-1.0-CoreML/tree/main/conversion
- Aplicación que usa esta build: https://dictate.tech
- Dataset Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Dataset Vaani-transcription-part: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-transcription-part
