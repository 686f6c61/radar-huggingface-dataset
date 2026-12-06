# Serkan007/sensevoice-small-coreml

## Resumen

SenseVoiceSmall CoreML es una conversión del modelo de reconocimiento automático del habla (ASR) SenseVoiceSmall, desarrollado originalmente por FunAudioLLM (Alibaba DAMO Academy), a formato CoreML para su ejecución nativa en dispositivos Apple Silicon, incluyendo el Neural Engine (ANE). La conversión la firma el usuario Serkan007 y está pensada para integrarse en FluidAudio, una librería de inferencia de audio para Apple. El modelo original es un ASR multilingüe de aproximadamente 234 millones de parámetros con arquitectura no autorregresiva (encoder SANM más una única cabeza CTC), lo que le permite emitir toda la transcripción en un solo paso hacia delante.

La relevancia de esta ficha radica en que traslada un modelo ASR competitivo a inferencia completamente local en Mac y, potencialmente, iPhone, sin dependencia de servidores. Emplea una cuantización INT8 que reduce el peso a la mitad (225 MB frente a 447 MB en FP16) sin pérdida de precisión medible en los conjuntos canónicos. El pipeline se divide en tres etapas: un preprocesador en FP32 sobre CPU que genera características LFR de 560 dimensiones, el encoder más CTC en FP16/INT8 sobre ANE, y una decodificación greedy-CTC en el host.

El modelo cubre más de 50 idiomas según la model card, aunque los idiomas declarados explícitamente son chino mandarín, inglés, japonés, coreano y cantonés. Incluye etiquetas de emoción y de eventos de audio. La licencia es la del modelo original (sensevoice-upstream), no una licencia propia de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo (encoder SANM + cabeza CTC única) |
| Parametros totales | ~234 M (modelo base SenseVoiceSmall) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio variable; buckets de frames T ∈ [128, 256, 512, 1024, 1800]) |
| Tipos de cuantizacion | FP32 (preprocesador y fallback), FP16 (encoder por defecto), INT8 simétrico lineal por pesos (variante ligera) |
| Idiomas soportados | zh, en, ja, ko, yue (declarados); la model card menciona 50+ idiomas en el modelo base |
| Licencia | sensevoice-upstream (licencia del modelo original de FunAudioLLM) |
| Formato de pesos | CoreML `.mlmodelc` (compilado), `vocab.json` (SentencePiece, 25 055 tokens) |

## Arquitectura y entrenamiento

El modelo base SenseVoiceSmall es un transformer no autorregresivo con encoder SANM (Self-Attention with Non-parametric Memory, según la nomenclatura de FunASR) y una sola cabeza CTC. Esto significa que una única pasada hacia delante produce todos los tokens de salida, a diferencia de los modelos ASR autorregresivos tipo encoder-decoder. La salida incluye cuatro posiciones iniciales reservadas para los tokens de consulta de idioma, emoción, evento de audio y normalización de texto (ITN), seguidas de la transcripción. El vocabulario es de 25 055 tokens SentencePiece.

La conversión a CoreML se realizó mediante `torch.jit.trace` y coremltools 8.3 (iOS 17), con formas enumeradas (`EnumeratedShapes`) para los buckets de frames. No hay reentrenamiento: el repo solo contiene una conversión de formato. El preprocesador reproduce el front-end `WavFrontend` de FunASR (fbank80 estilo Kaldi, LFR con m=7, n=6 y CMVN) con una discrepancia máxima de aproximadamente 2e-5 respecto a la referencia. La cuantización INT8 es post-entrenamiento con esquema `linear_symmetric` y se reporta como neutra en precisión.

## Capacidades

- Reconocimiento automático del habla multilingüe (zh, en, ja, ko, yue declarados; 50+ idiomas en el modelo base).
- Detección automática de idioma mediante el índice de embedding `language` (0 = auto).
- Etiquetado de emoción en la salida (por ejemplo, NEUTRAL) como token de consulta.
- Etiquetado de eventos de audio (por ejemplo, Speech) como token de consulta.
- Normalización de texto inversa (ITN) conmutable mediante el índice `textnorm` (14 = con ITN, 15 = sin ITN).
- Inferencia no autorregresiva: una sola pasada produce toda la transcripción, lo que reduce la latencia.
- Ejecución en el Neural Engine de Apple Silicon con la variante FP16 o INT8.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.

## Casos de uso

- Transcripción local en Mac: integrar el `.mlmodelc` en una app macOS para dictado o subtitulado sin enviar audio a la nube, aprovechando la inferencia en ANE y el bajo consumo del formato INT8 (225 MB).
- Subtitulado de reuniones y videollamadas: el modelo procesa audio de 16 kHz con buckets de hasta 1800 frames y RTFx de 14,5 en el bucket mayor, suficiente para transcripción casi en tiempo real en clips de varios minutos.
- Aplicaciones iOS de accesibilidad: transcripción en dispositivo para personas con discapacidad auditiva, sin dependencia de red, usando la variante FP16 en ANE (pendiente de medición en iPhone según la model card).
- Análisis de contenido multimedia: extracción de transcripciones con etiquetas de emoción y eventos de audio para indexación o moderación de archivos de audio y vídeo.
- Asistentes de voz multilingües: detección automática de idioma (zh, en, ja, ko, yue) para enrutar consultas en aplicaciones de atención al cliente o asistentes personales.
- Pipeline de investigación ASR: servir como referencia de paridad entre PyTorch/FunASR y CoreML para validar conversiones, dado que la model card reporta una coincidencia del 100 % en el argmax CTC.
- Herramientas de transcripción para periodistas o investigadores: procesamiento por lotes de entrevistas en local con la variante FP32 en CPU cuando no hay ANE disponible.

## Benchmarks y rendimiento

| Benchmark | Modelo / variante | Resultado | Notas |
|---|---|---|---|
| LibriSpeech test-clean (WER) | CoreML ANE FP16 | 3,21 % | n=100, torch 3,26 %; referencia publicada ~3,1 % |
| LibriSpeech test-clean (WER) | CoreML INT8 | 3,22 % → 3,25 % | n=2620, Δ +0,03 pp frente a FP16 |
| AISHELL-1 test (CER) | CoreML INT8 | 3,09 % | n=7176, Δ 0,00 pp frente a FP16 |
| FLEURS en_us (WER) | CoreML ANE | 9,52 % | n=100, idéntico a torch, RTFx 402 |
| FLEURS cmn_hans_cn (CER) | CoreML ANE | 9,57 % | n=100, torch 9,60 %, Δ −0,03 pp, RTFx 372 |
| Paridad torch ↔ CoreML | argmax CTC | 100 % | Sobre audio real |
| RTFx por bucket (clip 5,55 s, ANE) | 128 / 256 / 512 / 1024 / 1800 | 524 / 274 / 97 / 36 / 14,5 | M-series; iPhone ANE no medido |

## Requisitos de hardware

- VRAM/RAM: pico de 0,32 GB en INT8 y 0,54 GB en FP16 según la model card; el preprocesador FP32 ocupa 3 MB y el encoder FP32 de fallback 897 MB en disco.
- GPU/SoC recomendados: Apple Silicon con Neural Engine (series M y chips A recientes). El encoder FP16 requiere `computeUnits = .cpuAndNeuralEngine`; en CPU/GPU FP16 produce NaN.
- Sin ANE: usar la variante `SenseVoiceSmall_fp32.mlmodelc`, que funciona en cualquier unidad de cómputo.
- Cabe en cualquier Mac con Apple Silicon; el tamaño INT8 (225 MB) es apto para apps móviles.
- Despliegue: CoreML nativo, integración con FluidAudio; no aplica vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia/throughput: RTFx de 524 en el bucket de 128 frames hasta 14,5 en el de 1800 frames (M-series).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SenseVoiceSmall CoreML (esta ficha) | ~234 M | audio variable, buckets hasta 1800 frames | zh, en, ja, ko, yue (50+ en base) | sensevoice-upstream | CoreML |
| Whisper small (OpenAI) | ~244 M | 30 s fijos por ventana | ~99 idiomas | MIT | safetensors, GGUF, CoreML (terceros) |
| Whisper base (OpenAI) | ~74 M | 30 s fijos | ~99 idiomas | MIT | safetensors, GGUF |
| SenseVoiceSmall original (FunAudioLLM) | ~234 M | audio variable | zh, en, ja, ko, yue | sensevoice-upstream | PyTorch (FunASR) |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; los valores de WER/CER de la sección anterior corresponden únicamente a SenseVoiceSmall.

## Limitaciones y advertencias

- El encoder FP16 produce NaN si se ejecuta en la ruta CPU/GPU FP16; es obligatorio cargarlo con `.cpuAndNeuralEngine` o usar la variante FP32.
- El preprocesador debe ejecutarse en FP32: el espectro de potencia y el logaritmo exceden el rango de FP16.
- La salida bruta incluye etiquetas `<|...|>` que deben eliminarse en el host para obtener la transcripción limpia.
- El modelo solo cubre ASR con etiquetas; no genera texto libre, no razona y no soporta tool calling.
- Los idiomas declarados son cinco; el soporte de 50+ idiomas del modelo base no está verificado en esta conversión.
- La licencia sensevoice-upstream condiciona el uso comercial; debe revisarse el repositorio de FunAudioLLM antes de producción.
- El rendimiento en iPhone no está medido (solo M-series); la latencia en dispositivos móviles es una incógnita.
- Riesgo de alucinación inherente a los modelos CTC en audio ruidoso o con solapamiento de hablantes; no se documentan mitigaciones específicas.
- Repo con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Serkan007/sensevoice-small-coreml
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Repositorio SenseVoice: https://github.com/FunAudioLLM/SenseVoice
- FunASR: https://github.com/modelscope/FunASR
- FluidAudio: https://github.com/FluidInference/FluidAudio
- Issues de referencia FluidAudio: #645 / #646 (mencionados en la model card)
