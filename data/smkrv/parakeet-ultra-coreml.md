# smkrv/parakeet-ultra-coreml

## Resumen

parakeet-ultra-coreml es la conversión a Core ML de moondream/parakeet-ultra, un ajuste de posentrenamiento a precisión completa sobre nvidia/parakeet-tdt-0.6b-v3. Lo publica el usuario smkrv y está pensado para ejecutar reconocimiento automático de voz (ASR) en Apple Silicon mediante la librería FluidAudio. Mantiene la misma arquitectura, tokenizador, convenciones de salida y contrato de componentes que la versión v3, por lo que funciona como reemplazo directo en integraciones existentes.

El modelo emplea una arquitectura RNNT (transducer) con decoder TDT (Token-and-Duration Transducer) y un encoder de aproximadamente 0,6 mil millones de parámetros. Soporta 25 idiomas europeos y está empaquetado en cinco artefactos Core ML: encoder en int8 lineal por canal (595 MB), decoder y joint en fp16, preprocesador mel y vocabulario. El repo ocupa 0,6 GB.

Su relevancia radica en que ofrece mejor precisión que la v3 original (WER de 2,13 % frente a 2,27 % en LibriSpeech test-clean y 11,67 % frente a 14,81 % de media en FLEURS) con una velocidad prácticamente idéntica en la Neural Engine, lo que lo convierte en una opción atractiva para transcripción local en macOS e iOS sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT/TDT (transducer) con encoder, decoder de predicción y joint; exportada a Core ML |
| Parametros totales | aproximadamente 0,6 mil millones (heredados de parakeet-tdt-0.6b-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio fija de 15 s (mel [1,128,1501] → encoder [1,1024,188]) |
| Tipos de cuantizacion | encoder int8 lineal por canal; decoder y joint en fp16 |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (.mlmodelc), vocabulario JSON |
| Tamano del repo | 0,6 GB |
| Compatibilidad | iOS 17+ / macOS 14+ |
| Libreria | FluidAudio |

## Arquitectura y entrenamiento

El modelo es un transducer RNNT con decodificación TDT, la misma topología que nvidia/parakeet-tdt-0.6b-v3. El encoder procesa ventanas de audio de 15 segundos con un front-end mel de 128 bandas y produce representaciones de 1024 dimensiones con 188 frames temporales. El decoder actúa como red de predicción y el joint combina ambos con un paso único y top-K de 64. La exportación Core ML mantiene el encoder en int8 lineal por canal (595 MB) y el resto de componentes en fp16.

El ajuste Ultra es un posentrenamiento a precisión completa sobre el checkpoint v3, reexportando decoder y joint desde el checkpoint Ultra, mientras que el preprocesador y el vocabulario se reutilizan de v3. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La receta de conversión a Core ML está publicada en el repositorio FluidInference/mobius, bajo `models/stt/parakeet-ultra/coreml`.

## Capacidades

- Reconocimiento automático de voz (ASR) en 25 idiomas europeos con salida de transcripción.
- Decodificación TDT con paso único y top-K 64, optimizada para la Neural Engine de Apple.
- Procesamiento de audio en ventanas fijas de 15 segundos.
- Ejecución local en Apple Silicon (macOS 14+ e iOS 17+) mediante FluidAudio.
- Integración mediante API Swift (`AsrModels.downloadAndLoad`, `AsrManager`) y CLI (`fluidaudiocli transcribe`).
- Compatibilidad drop-in con el contrato de componentes de parakeet-tdt-0.6b-v3.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local en aplicaciones macOS: integrar el modelo con FluidAudio para convertir audio a texto sin enviar datos a servidores, aprovechando la ventana de 15 s y la ejecución en la Neural Engine.
- Subtitulado y actas de reuniones en iOS: procesar segmentos de audio de hasta 15 s en el dispositivo para generar transcripciones multilingües en tiempo real.
- Dictado por voz en aplicaciones de productividad: usar la API Swift de FluidAudio para transcribir entradas de micrófono con baja latencia en equipos Apple Silicon.
- Indexación y búsqueda de archivos de audio: transcribir corpus de grabaciones en 25 idiomas europeos para habilitar búsqueda textual sobre el contenido hablado.
- Atención al cliente con análisis de llamadas: transcribir conversaciones grabadas para extraer métricas y resúmenes, con la ventaja de que el procesamiento es local y cumple con requisitos de privacidad.
- Investigación en lingüística computacional: comparar WER entre idiomas europeos usando los resultados publicados en FLEURS como referencia reproducible.
- Pipeline de accesibilidad: generar subtítulos automáticos en aplicaciones de vídeo para macOS e iOS aprovechando la compatibilidad con iOS 17+ y macOS 14+.

## Benchmarks y rendimiento

Datos publicados en la model card (FluidAudio, Mac serie M, corpus completos, WER a nivel de corpus):

| Benchmark | v3 (Core ML) | ultra (este repo) |
|---|---:|---:|
| LibriSpeech test-clean (2620 archivos) | 2,27 % | 2,13 % |
| LibriSpeech test-other (2939 archivos) | 4,12 % | 3,81 % |
| FLEURS, 24 idiomas × 100 muestras (media) | 14,81 % | 11,67 % |

El encoder int8 obtiene el mismo WER que una exportación fp16 (2,13 % / 3,79 %). La velocidad es similar a v3 ejecutada en la misma máquina: 126,7× frente a 128,6× en test-clean sobre la ANE. Ultra mejora en los 24 idiomas de FLEURS evaluados.

## Requisitos de hardware

- Plataforma: Apple Silicon exclusivamente (Neural Engine), con iOS 17+ o macOS 14+.
- VRAM/espacio: el encoder ocupa 595 MB en int8; el repo completo pesa 0,6 GB.
- GPU recomendadas: no aplica GPU discreta; se ejecuta en la Neural Engine de chips M-series y A-series compatibles.
- No cabe en GPUs de consumidor tipo RTX porque el formato es Core ML y no hay pesos GGUF ni safetensors publicados.
- Despliegue: FluidAudio (Swift) y fluidaudiocli; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: aproximadamente 126,7× tiempo real en test-clean sobre la ANE según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-ultra-coreml | ~0,6 B | ventana 15 s | 2,13 % | CC-BY-4.0 | Core ML, FluidAudio |
| nvidia/parakeet-tdt-0.6b-v3 (Core ML) | ~0,6 B | ventana 15 s | 2,27 % | CC-BY-4.0 (según upstream) | Core ML, FluidAudio |
| moondream/parakeet-ultra | ~0,6 B | ventana 15 s | no disponible en la información | CC-BY-4.0 | checkpoint original |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en el ecosistema Apple (Core ML, iOS 17+/macOS 14+); no es portable a otras plataformas sin reconversión.
- Ventana de audio fija de 15 s: audios más largos requieren segmentación externa.
- Cobertura limitada a 25 idiomas europeos; no se documentan idiomas asiáticos, africanos ni americanos distintos del inglés.
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar la licencia del checkpoint upstream y de los componentes v3 reutilizados.
- El WER en FLEURS (11,67 % de media) indica margen de error notable en audio no inglés; validar por idioma antes de producción.
- Depende de una versión de FluidAudio "≥ next release" según la model card, lo que puede implicar incompatibilidades con versiones actuales.
- No se documentan capacidades de puntuación, diarización ni marcas de tiempo.

## Enlaces

- Hugging Face: https://huggingface.co/smkrv/parakeet-ultra-coreml
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Checkpoint upstream de referencia: nvidia/parakeet-tdt-0.6b-v3 (no se proporciona URL directa en la información)
- Receta de conversión: https://github.com/FluidInference/mobius (ruta `models/stt/parakeet-ultra/coreml`)
